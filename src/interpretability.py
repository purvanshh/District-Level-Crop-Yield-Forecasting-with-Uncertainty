"""
Step 5: Interpretability with focus on risk drivers.

Uses SHAP (SHapley Additive exPlanations) to identify:
1. Global drivers: Which features most influence the median yield prediction?
2. Downside risk drivers: Which features push predictions into the lower quantile?
3. District-level variation: Do different districts have different dominant drivers?

SHAP is preferred over permutation importance because it provides *directional*
explanations (a feature can push yield up or down) and *per-prediction*
attributions, essential for a decision-support tool.
"""
import numpy as np
import pandas as pd
import warnings
from pathlib import Path

try:
    import shap
    HAS_SHAP = True
except ImportError:
    HAS_SHAP = False

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    HAS_MPL = True
except ImportError:
    HAS_MPL = False


def compute_shap_values(
    model,
    X_train: np.ndarray,
    X_test: np.ndarray,
    feature_names: list[str],
    model_type: str = "tree",
) -> dict | None:
    """
    Compute SHAP values for the given model.

    Returns dict with 'shap_values', 'expected_value', 'feature_names',
    and 'X_test' for downstream analysis.
    """
    if not HAS_SHAP:
        print("  [SKIP] SHAP not installed. pip install shap")
        return None

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")

        if model_type == "tree":
            explainer = shap.TreeExplainer(model)
            shap_values = explainer.shap_values(X_test)
        else:
            # Bayesian Ridge: use KernelExplainer with a subsample of training data
            background = shap.sample(pd.DataFrame(X_train), min(100, len(X_train)))
            explainer = shap.KernelExplainer(model.predict, background)
            shap_values = explainer.shap_values(X_test)

    return {
        "shap_values": shap_values,
        "expected_value": explainer.expected_value,
        "feature_names": feature_names,
        "X_test": X_test,
    }


def global_feature_importance(shap_result: dict) -> pd.DataFrame:
    """
    Rank features by mean |SHAP| value — the average magnitude of each
    feature's contribution to predictions across the test set.
    """
    if shap_result is None:
        return pd.DataFrame()

    vals = shap_result["shap_values"]
    names = shap_result["feature_names"]

    importance = pd.DataFrame({
        "feature": names,
        "mean_abs_shap": np.abs(vals).mean(axis=0),
        "std_shap": vals.std(axis=0),
        "mean_shap": vals.mean(axis=0),
    }).sort_values("mean_abs_shap", ascending=False).reset_index(drop=True)

    return importance


def analyze_risk_drivers(
    shap_result: dict,
    y_pred_q10: np.ndarray,
    y_pred_q50: np.ndarray,
) -> pd.DataFrame:
    """
    Identify features that drive downside risk: features whose SHAP values
    are most negative when predictions fall into the lower tail.

    Focus on samples where the prediction interval is wide (high uncertainty)
    or where q10 is particularly low relative to q50.
    """
    if shap_result is None:
        return pd.DataFrame()

    vals = shap_result["shap_values"]
    names = shap_result["feature_names"]

    # Identify "at-risk" predictions: where q10 is far below q50
    risk_gap = y_pred_q50 - y_pred_q10
    high_risk_mask = risk_gap > np.percentile(risk_gap, 75)

    if high_risk_mask.sum() == 0:
        high_risk_mask = np.ones(len(y_pred_q50), dtype=bool)

    # For high-risk samples, which features push yield downward?
    risk_shap = vals[high_risk_mask]
    risk_drivers = pd.DataFrame({
        "feature": names,
        "mean_shap_high_risk": risk_shap.mean(axis=0),
        "mean_abs_shap_high_risk": np.abs(risk_shap).mean(axis=0),
    }).sort_values("mean_shap_high_risk").reset_index(drop=True)

    return risk_drivers


def compare_districts(
    shap_result: dict,
    district_labels: np.ndarray,
    top_n_features: int = 5,
) -> dict:
    """
    Compare the top SHAP drivers for each district.
    Returns a dict of district → top features.
    """
    if shap_result is None:
        return {}

    vals = shap_result["shap_values"]
    names = shap_result["feature_names"]

    district_importance = {}
    for dist in np.unique(district_labels):
        mask = district_labels == dist
        if mask.sum() < 2:
            continue
        dist_shap = np.abs(vals[mask]).mean(axis=0)
        top_idx = np.argsort(dist_shap)[-top_n_features:][::-1]
        district_importance[dist] = [
            (names[i], round(float(dist_shap[i]), 2)) for i in top_idx
        ]

    return district_importance


def save_shap_plots(shap_result: dict, output_dir: Path):
    """Save SHAP summary plots if matplotlib is available."""
    if shap_result is None or not HAS_MPL or not HAS_SHAP:
        return

    output_dir.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(10, 8))
    shap.summary_plot(
        shap_result["shap_values"],
        features=shap_result["X_test"],
        feature_names=shap_result["feature_names"],
        show=False,
    )
    plt.tight_layout()
    plt.savefig(output_dir / "shap_summary.png", dpi=150, bbox_inches="tight")
    plt.close()

    fig, ax = plt.subplots(figsize=(10, 6))
    shap.summary_plot(
        shap_result["shap_values"],
        features=shap_result["X_test"],
        feature_names=shap_result["feature_names"],
        plot_type="bar",
        show=False,
    )
    plt.tight_layout()
    plt.savefig(output_dir / "shap_importance_bar.png", dpi=150, bbox_inches="tight")
    plt.close()


def generate_interpretability_report(
    importance: pd.DataFrame,
    risk_drivers: pd.DataFrame,
    district_comparison: dict,
) -> str:
    """Generate markdown interpretability report."""
    lines = [
        "# Model Interpretability Report",
        "",
        "## Global Feature Importance (Mean |SHAP|)",
        "",
    ]

    if not importance.empty:
        lines.append("| Rank | Feature | Mean |SHAP| | Direction (mean SHAP) |")
        lines.append("|------|---------|-------------|----------------------|")
        for i, row in importance.head(15).iterrows():
            direction = "+" if row["mean_shap"] > 0 else "-"
            lines.append(
                f"| {i+1} | {row['feature']} | {row['mean_abs_shap']:.1f} | "
                f"{direction}{abs(row['mean_shap']):.1f} |"
            )
    else:
        lines.append("SHAP analysis not available.")

    lines += ["", "## Downside Risk Drivers", ""]

    if not risk_drivers.empty:
        lines.append(
            "Features most associated with low-yield outcomes "
            "(negative SHAP = pushes yield down):"
        )
        lines.append("")
        lines.append("| Feature | Mean SHAP (high-risk samples) |")
        lines.append("|---------|------------------------------|")
        negative = risk_drivers[risk_drivers["mean_shap_high_risk"] < 0].head(10)
        for _, row in negative.iterrows():
            lines.append(
                f"| {row['feature']} | {row['mean_shap_high_risk']:.1f} |"
            )

    if not importance.empty:
        # Group-level importance reduces false precision when features are correlated.
        def _feature_group(name: str) -> str:
            if "lag" in name or "yield_" in name:
                return "Yield History"
            if "temperature" in name or "precipitation" in name or "humidity" in name or "aridity" in name or "temp_x_" in name:
                return "Weather"
            if "district" in name or "crop" in name or "season" in name or "soil" in name:
                return "Categorical Context"
            if "year" in name:
                return "Temporal"
            if "missing" in name or "break_flag" in name:
                return "Data Quality Flags"
            if name == "area":
                return "Area"
            return "Other"

        grouped = importance.copy()
        grouped["group"] = grouped["feature"].map(_feature_group)
        grouped_table = (
            grouped.groupby("group", as_index=False)["mean_abs_shap"]
            .sum()
            .sort_values("mean_abs_shap", ascending=False)
        )
        lines += ["", "## Grouped Importance (for correlated features)", ""]
        lines.append(grouped_table.to_markdown(index=False))

    lines += ["", "## Feature Importance by District", ""]
    if district_comparison:
        for dist, feats in sorted(district_comparison.items()):
            feat_str = ", ".join(f"{f} ({v})" for f, v in feats)
            lines.append(f"- **{dist}**: {feat_str}")
    else:
        lines.append("District comparison not available.")

    lines += [
        "",
        "## SHAP Caveats",
        "",
        "- Correlated predictors (for example `yield_lag1`, `yield_expanding_mean`, "
        "`yield_per_area_lag1`) share attribution mass; feature-level rankings can "
        "swap without changing model behavior.",
        "- Label-encoded categoricals are suitable for tree SHAP, but encoded values "
        "should not be interpreted as ordinal effects.",
        "- SHAP explains model behavior, not causal agronomy. Use explanations as "
        "diagnostics, not policy conclusions.",
    ]

    return "\n".join(lines) + "\n"

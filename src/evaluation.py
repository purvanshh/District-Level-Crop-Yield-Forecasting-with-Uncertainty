"""
Step 4: Evaluation metrics that matter for decision-making under uncertainty.

Standard point-prediction metrics (RMSE, MAE) measure central tendency accuracy.
But for a decision-support tool, *interval quality* matters more: are the
uncertainty bounds trustworthy?

PICP (Prediction Interval Coverage Probability): What fraction of true values
fall within [q10, q90]? Nominal target for 80% interval = 0.80.

PINAW (Prediction Interval Normalized Average Width): How wide are the
intervals relative to the data range? Narrower is better *given adequate coverage*.
A model with 100% coverage but interval width spanning the entire data range
is useless — it's just saying "yield will be somewhere between 0 and max."
"""
import numpy as np
import pandas as pd
from src.models import PredictionResult


def rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    return float(np.sqrt(np.mean((y_true - y_pred) ** 2)))


def mae(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    return float(np.mean(np.abs(y_true - y_pred)))


def wape(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Weighted Absolute Percentage Error (robust when true values are small)."""
    denom = np.sum(np.abs(y_true))
    if denom == 0:
        return float("nan")
    return float(np.sum(np.abs(y_true - y_pred)) / denom * 100)


def mape(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Mean Absolute Percentage Error, excluding zero actuals."""
    mask = y_true != 0
    if mask.sum() == 0:
        return float("nan")
    return float(np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100)


def mean_pinball_loss(
    y_true: np.ndarray, q10: np.ndarray, q50: np.ndarray, q90: np.ndarray
) -> float:
    """Average pinball loss across 10th/50th/90th quantiles."""
    def _pinball(y, yhat, q):
        e = y - yhat
        return np.mean(np.maximum(q * e, (q - 1) * e))

    loss = (
        _pinball(y_true, q10, 0.1)
        + _pinball(y_true, q50, 0.5)
        + _pinball(y_true, q90, 0.9)
    ) / 3.0
    return float(loss)


def picp(y_true: np.ndarray, q_lower: np.ndarray, q_upper: np.ndarray) -> float:
    """Prediction Interval Coverage Probability."""
    covered = (y_true >= q_lower) & (y_true <= q_upper)
    return float(covered.mean())


def pinaw(
    q_lower: np.ndarray, q_upper: np.ndarray, y_range: float
) -> float:
    """
    Prediction Interval Normalized Average Width.
    Normalized by the range of observed y to make it scale-independent.
    """
    if y_range == 0:
        return float("nan")
    widths = q_upper - q_lower
    return float(np.mean(widths) / y_range)


def evaluate_model(
    y_true: np.ndarray, result: PredictionResult
) -> dict:
    """Full evaluation of a single model's predictions."""
    y_range = y_true.max() - y_true.min()

    metrics = {
        "model": result.model_name,
        "rmse": rmse(y_true, result.q50),
        "mae": mae(y_true, result.q50),
        "wape": wape(y_true, result.q50),
        "mape": mape(y_true, result.q50),
        "pinball_mean": mean_pinball_loss(y_true, result.q10, result.q50, result.q90),
        "picp_80": picp(y_true, result.q10, result.q90),
        "pinaw_80": pinaw(result.q10, result.q90, y_range),
        "mean_interval_width": float(np.mean(result.q90 - result.q10)),
        "median_interval_width": float(np.median(result.q90 - result.q10)),
    }
    return metrics


def analyze_uncertainty_by_group(
    df_test: pd.DataFrame,
    result: PredictionResult,
    group_col: str,
) -> pd.DataFrame:
    """
    Analyze how prediction interval width and coverage vary across groups
    (e.g., by season or district). Identifies where the model is unreliable.
    """
    df = df_test.copy()
    df["q10"] = result.q10
    df["q50"] = result.q50
    df["q90"] = result.q90
    df["interval_width"] = result.q90 - result.q10
    df["covered"] = (df["yield"] >= df["q10"]) & (df["yield"] <= df["q90"])
    df["abs_error"] = np.abs(df["yield"] - df["q50"])

    summary = df.groupby(group_col).agg(
        n_samples=("yield", "count"),
        mean_yield=("yield", "mean"),
        mean_prediction=("q50", "mean"),
        mae=("abs_error", "mean"),
        coverage=("covered", "mean"),
        mean_interval_width=("interval_width", "mean"),
    ).round(2)

    return summary


def analyze_error_by_yield_decile(
    df_test: pd.DataFrame,
    result: PredictionResult,
    n_bins: int = 10,
) -> pd.DataFrame:
    """
    Slice error/coverage by actual-yield decile to detect heteroscedastic failures.
    """
    df = df_test.copy()
    df["q10"] = result.q10
    df["q50"] = result.q50
    df["q90"] = result.q90
    df["abs_error"] = np.abs(df["yield"] - df["q50"])
    df["covered"] = (df["yield"] >= df["q10"]) & (df["yield"] <= df["q90"])

    # qcut can fail with many ties; duplicates='drop' keeps robust behavior
    df["yield_decile"] = pd.qcut(
        df["yield"], q=n_bins, labels=False, duplicates="drop"
    )
    df["interval_width"] = df["q90"] - df["q10"]
    summary = df.groupby("yield_decile").agg(
        n_samples=("yield", "count"),
        mean_yield=("yield", "mean"),
        mae=("abs_error", "mean"),
        coverage=("covered", "mean"),
        mean_interval_width=("interval_width", "mean"),
    )
    return summary.round(2)


def analyze_low_data_regimes(
    df_test: pd.DataFrame,
    result: PredictionResult,
    history_col: str = "_n_historical_years",
) -> pd.DataFrame | None:
    """
    Evaluate uncertainty where historical depth is low vs high.
    """
    if history_col not in df_test.columns:
        return None

    df = df_test.copy()
    df["q10"] = result.q10
    df["q50"] = result.q50
    df["q90"] = result.q90
    df["abs_error"] = np.abs(df["yield"] - df["q50"])
    df["covered"] = (df["yield"] >= df["q10"]) & (df["yield"] <= df["q90"])
    df["interval_width"] = df["q90"] - df["q10"]

    bins = [-np.inf, 4, 8, np.inf]
    labels = ["low_history_<=4", "mid_history_5_8", "high_history_>=9"]
    df["history_regime"] = pd.cut(df[history_col], bins=bins, labels=labels)

    summary = df.groupby("history_regime").agg(
        n_samples=("yield", "count"),
        mae=("abs_error", "mean"),
        coverage=("covered", "mean"),
        mean_interval_width=("interval_width", "mean"),
    ).round(2)
    return summary


def interval_reliability_by_width_bin(
    df_test: pd.DataFrame,
    result: PredictionResult,
    n_bins: int = 5,
) -> pd.DataFrame:
    """
    Reliability view: does empirical coverage vary with predicted interval width?
    """
    df = df_test.copy()
    df["interval_width"] = result.q90 - result.q10
    df["covered"] = (df["yield"] >= result.q10) & (df["yield"] <= result.q90)
    df["width_bin"] = pd.qcut(df["interval_width"], q=n_bins, duplicates="drop")

    rel = df.groupby("width_bin").agg(
        n_samples=("yield", "count"),
        mean_interval_width=("interval_width", "mean"),
        empirical_coverage=("covered", "mean"),
    ).round(3)
    return rel


def generate_evaluation_report(
    all_metrics: list[dict],
    season_analysis: pd.DataFrame | None,
    district_analysis: pd.DataFrame | None,
    crop_analysis: pd.DataFrame | None = None,
    decile_analysis: pd.DataFrame | None = None,
    regime_analysis: pd.DataFrame | None = None,
    reliability_analysis: pd.DataFrame | None = None,
) -> str:
    """Generate a markdown evaluation report."""
    lines = [
        "# Model Evaluation Report",
        "",
        "## Point Prediction Metrics (Median)",
        "",
        "| Model | RMSE | MAE | WAPE (%) | MAPE (%) | Mean Pinball |",
        "|-------|------|-----|----------|----------|--------------|",
    ]

    for m in all_metrics:
        lines.append(
            f"| {m['model']} | {m['rmse']:,.0f} | {m['mae']:,.0f} | "
            f"{m['wape']:.1f} | {m['mape']:.1f} | {m['pinball_mean']:.1f} |"
        )

    lines += [
        "",
        "## Uncertainty Calibration (80% Prediction Interval)",
        "",
        "| Model | PICP (target: 0.80) | PINAW | Mean Width |",
        "|-------|---------------------|-------|------------|",
    ]

    for m in all_metrics:
        lines.append(
            f"| {m['model']} | {m['picp_80']:.3f} | {m['pinaw_80']:.3f} | "
            f"{m['mean_interval_width']:,.0f} |"
        )

    lines += [
        "",
        "### Interpreting These Metrics",
        "- **PICP close to 0.80**: The model's 80% intervals contain the true "
        "value ~80% of the time. If PICP >> 0.80, intervals are too wide "
        "(conservative). If PICP << 0.80, intervals are too narrow (overconfident).",
        "- **PINAW as low as possible**: Given adequate coverage, narrower intervals "
        "are more useful for decision-making.",
    ]

    if season_analysis is not None:
        lines += ["", "## Uncertainty by Season", ""]
        lines.append(season_analysis.to_markdown())

    if crop_analysis is not None:
        lines += ["", "## Uncertainty by Crop", ""]
        lines.append(crop_analysis.to_markdown())

    if district_analysis is not None:
        lines += ["", "## Uncertainty by District (Test Set)", ""]
        lines.append(district_analysis.to_markdown())

        # Flag unreliable districts
        if "coverage" in district_analysis.columns:
            unreliable = district_analysis[district_analysis["coverage"] < 0.5]
            if len(unreliable) > 0:
                lines += [
                    "",
                    "### Districts Where Model is Unreliable (Coverage < 50%)",
                    "",
                ]
                for dist in unreliable.index:
                    row = unreliable.loc[dist]
                    lines.append(
                        f"- **{dist}**: coverage={row['coverage']:.0%}, "
                        f"MAE={row['mae']:,.0f}, "
                        f"samples={int(row['n_samples'])}"
                    )

    if decile_analysis is not None:
        lines += ["", "## Error by Actual Yield Decile", ""]
        lines.append(decile_analysis.to_markdown())

    if regime_analysis is not None:
        lines += ["", "## Uncertainty by Data Regime", ""]
        lines.append(regime_analysis.to_markdown())

    if reliability_analysis is not None:
        lines += ["", "## Interval Reliability by Width Bin", ""]
        lines.append(reliability_analysis.to_markdown())
        lines += [
            "",
            "Interpretation: empirical coverage should be stable across width bins. "
            "If narrow-bin coverage is very low, the model is overconfident in seemingly "
            "easy cases.",
        ]

    return "\n".join(lines) + "\n"

"""
Main pipeline orchestrator.

Runs all seven steps in sequence, producing:
1. A data quality report (markdown)
2. Trained models with uncertainty
3. An evaluation report (markdown)
4. An interpretability report (markdown + SHAP plots)
5. A decision-support forecast report (markdown + CSV)
"""
import numpy as np
import pandas as pd
from pathlib import Path

from src.config import OUTPUT_DIR, MODEL_DIR, TEMPORAL_SPLIT_YEAR
from src.data_audit import load_raw_data, build_panel, validate_data, generate_quality_report
from src.feature_engineering import engineer_features
from src.models import train_all_models
from src.evaluation import (
    evaluate_model,
    analyze_uncertainty_by_group,
    analyze_error_by_yield_decile,
    analyze_low_data_regimes,
    interval_reliability_by_width_bin,
    generate_evaluation_report,
)
from src.interpretability import (
    compute_shap_values, global_feature_importance, analyze_risk_drivers,
    compare_districts, save_shap_plots, generate_interpretability_report,
)
from src.decision_support import build_forecast_table, generate_decision_report


def _prepare_train_test(
    df: pd.DataFrame, feature_cols: list[str], target: str = "yield"
) -> tuple:
    """
    Temporal train/test split. Training on years <= TEMPORAL_SPLIT_YEAR,
    testing on years after. This prevents temporal leakage — we never
    train on future data to predict the past.
    """
    # Drop rows where critical features are NaN (from lagging)
    required_non_null = ["yield_lag1"]
    mask = df[required_non_null].notna().all(axis=1)
    df_clean = df[mask].copy()

    # Fill remaining NaNs with column medians (for features like yield_lag2
    train_mask = df_clean["year"] <= TEMPORAL_SPLIT_YEAR
    test_mask = df_clean["year"] > TEMPORAL_SPLIT_YEAR

    df_train = df_clean[train_mask].copy()
    df_test = df_clean[test_mask].copy()

    # Fit imputation statistics on TRAIN ONLY to avoid leakage from test period.
    train_medians = {}
    for col in feature_cols:
        train_medians[col] = df_train[col].median()
        if pd.isna(train_medians[col]):
            train_medians[col] = 0.0
        if df_train[col].isna().any():
            df_train[col] = df_train[col].fillna(train_medians[col])
        if df_test[col].isna().any():
            df_test[col] = df_test[col].fillna(train_medians[col])

    X_train = df_train[feature_cols].values
    y_train = df_train[target].values
    X_test = df_test[feature_cols].values
    y_test = df_test[target].values

    return X_train, y_train, X_test, y_test, df_train, df_test, train_medians


def run_pipeline():
    """Execute the full forecasting pipeline."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    # === STEP 1: Data Audit ===
    print("=" * 60)
    print("STEP 1: Data Audit & Restructuring")
    print("=" * 60)

    raw_df = load_raw_data()
    print(f"  Loaded raw data: {raw_df.shape[0]} rows, {raw_df.shape[1]} columns")

    panel = build_panel(raw_df)
    print(f"  Built panel: {panel.shape[0]} rows")
    print(f"  Districts: {panel['district'].nunique()}")
    print(f"  Crops: {panel['crop'].nunique()}")
    print(f"  Years: {panel['year'].min()} – {panel['year'].max()}")

    report = validate_data(panel)
    report_path = generate_quality_report(report)
    print(f"  Data quality report: {report_path}")

    if report["suspicious_yields"]:
        print(f"  WARNING: {len(report['suspicious_yields'])} suspicious yield values detected")
    if report["year_gaps"]:
        print(f"  WARNING: {len(report['year_gaps'])} district-crop groups have missing years")

    panel.to_csv(OUTPUT_DIR / "panel_data.csv", index=False)

    # === STEP 2: Feature Engineering ===
    print("\n" + "=" * 60)
    print("STEP 2: Feature Engineering")
    print("=" * 60)

    df_features, encoders, feature_cols = engineer_features(panel)
    print(f"  Engineered {len(feature_cols)} features:")
    for f in feature_cols:
        print(f"    - {f}")

    # Add helper column for decision support: history available BEFORE current row.
    # Using total group count would leak future availability.
    df_features = df_features.sort_values(["district", "crop", "season", "year"]).copy()
    df_features["_n_historical_years"] = df_features.groupby(
        ["district", "crop", "season"]
    ).cumcount()

    # === STEP 3: Train/Test Split & Modeling ===
    print("\n" + "=" * 60)
    print("STEP 3: Modeling with Uncertainty")
    print("=" * 60)

    X_train, y_train, X_test, y_test, df_train, df_test, train_medians = _prepare_train_test(
        df_features, feature_cols
    )
    print(f"  Train: {len(X_train)} samples (years ≤ {TEMPORAL_SPLIT_YEAR})")
    print(f"  Test:  {len(X_test)} samples (years > {TEMPORAL_SPLIT_YEAR})")

    if len(X_test) == 0:
        print("  ERROR: No test data. Check TEMPORAL_SPLIT_YEAR.")
        return

    models = train_all_models(X_train, y_train)
    print(f"  Trained {len(models)} models")

    # === STEP 4: Evaluation ===
    print("\n" + "=" * 60)
    print("STEP 4: Evaluation")
    print("=" * 60)

    all_metrics = []
    all_results = {}
    for name, model in models.items():
        result = model.predict(X_test)
        all_results[name] = result
        metrics = evaluate_model(y_test, result)
        all_metrics.append(metrics)
        print(f"  {result.model_name}:")
        print(f"    RMSE={metrics['rmse']:,.0f}  MAE={metrics['mae']:,.0f}  "
              f"MAPE={metrics['mape']:.1f}%")
        print(f"    PICP(80%)={metrics['picp_80']:.3f}  "
              f"PINAW={metrics['pinaw_80']:.3f}")

    # Model selection balances interval calibration, point accuracy, and
    # robustness. For a decision-support tool, slightly conservative intervals
    # (PICP > 0.80) are safer than overconfident ones (PICP < 0.80), and
    # extreme MAPE disqualifies a model from practical use.
    def _model_score(m):
        # Penalize under-coverage more than over-coverage.
        under_cov = max(0.0, 0.80 - m["picp_80"]) * 2.5
        over_cov = max(0.0, m["picp_80"] - 0.80) * 0.7
        width_term = 0.3 * m["pinaw_80"]
        point_term = 0.2 * (m["wape"] / 100.0)
        mape_penalty = max(0.0, m["mape"] - 200.0) / 300.0
        return under_cov + over_cov + width_term + point_term + mape_penalty

    best_name = min(all_metrics, key=_model_score)["model"]
    print(f"\n  Best model (balanced PICP + robustness): {best_name}")

    # Uncertainty analysis by season and district
    best_key = [k for k, v in models.items() if v.name == best_name][0]
    best_result = all_results[best_key]

    season_analysis = None
    crop_analysis = None
    district_analysis = None
    decile_analysis = None
    regime_analysis = None
    reliability_analysis = None
    if "season" in df_test.columns:
        season_analysis = analyze_uncertainty_by_group(
            df_test.reset_index(drop=True), best_result, "season"
        )
        print("\n  Uncertainty by Season:")
        print(season_analysis.to_string())

    if "crop" in df_test.columns:
        crop_analysis = analyze_uncertainty_by_group(
            df_test.reset_index(drop=True), best_result, "crop"
        )

    if "district" in df_test.columns:
        district_analysis = analyze_uncertainty_by_group(
            df_test.reset_index(drop=True), best_result, "district"
        )

    decile_analysis = analyze_error_by_yield_decile(
        df_test.reset_index(drop=True), best_result
    )
    regime_analysis = analyze_low_data_regimes(
        df_test.reset_index(drop=True), best_result, history_col="_n_historical_years"
    )
    reliability_analysis = interval_reliability_by_width_bin(
        df_test.reset_index(drop=True), best_result
    )

    eval_report = generate_evaluation_report(
        all_metrics,
        season_analysis,
        district_analysis,
        crop_analysis=crop_analysis,
        decile_analysis=decile_analysis,
        regime_analysis=regime_analysis,
        reliability_analysis=reliability_analysis,
    )
    eval_path = OUTPUT_DIR / "evaluation_report.md"
    eval_path.write_text(eval_report)
    print(f"\n  Evaluation report: {eval_path}")

    # Stress tests: quantify sensitivity to partial feature outages.
    stress_rows = []
    baseline_metrics = evaluate_model(y_test, best_result)
    stress_rows.append({
        "scenario": "baseline",
        "rmse": baseline_metrics["rmse"],
        "mae": baseline_metrics["mae"],
        "picp_80": baseline_metrics["picp_80"],
        "pinaw_80": baseline_metrics["pinaw_80"],
    })

    feature_index = {f: i for i, f in enumerate(feature_cols)}

    def _run_stress(name: str, cols_to_reset: list[str]):
        X_mod = X_test.copy()
        for c in cols_to_reset:
            if c in feature_index:
                X_mod[:, feature_index[c]] = train_medians.get(c, 0.0)
        result_mod = models[best_key].predict(X_mod)
        m = evaluate_model(y_test, result_mod)
        stress_rows.append({
            "scenario": name,
            "rmse": m["rmse"],
            "mae": m["mae"],
            "picp_80": m["picp_80"],
            "pinaw_80": m["pinaw_80"],
        })

    weather_cols = [
        "temperature", "precipitation", "humidity",
        "temperature_anomaly", "precipitation_anomaly", "humidity_anomaly",
        "temperature_zscore", "precipitation_zscore", "humidity_zscore",
        "temp_x_precip", "temp_x_humidity", "aridity_index",
    ]
    lag_cols = ["yield_lag1", "yield_lag2", "yield_per_area_lag1", "yield_yoy_change"]

    _run_stress("weather_features_missing", weather_cols)
    _run_stress("lag_features_missing", lag_cols)

    stress_df = pd.DataFrame(stress_rows)
    stress_path = OUTPUT_DIR / "stress_test_report.md"
    stress_text = [
        "# Stress Test Report",
        "",
        "These scenarios simulate partial upstream data failure to quantify robustness.",
        "",
        stress_df.to_markdown(index=False),
    ]
    stress_path.write_text("\n".join(stress_text) + "\n")
    print(f"  Stress test report: {stress_path}")

    # === STEP 5: Interpretability ===
    print("\n" + "=" * 60)
    print("STEP 5: Interpretability (SHAP)")
    print("=" * 60)

    # Always use a tree model for SHAP — TreeExplainer is exact for trees
    # and avoids the numerical instability of KernelExplainer on linear models
    # with label-encoded categoricals.
    shap_model = None
    shap_model_type = "tree"
    shap_model_label = None

    if "xgboost" in models:
        shap_model = models["xgboost"].models[0.5]
        shap_model_label = "XGBoost (median quantile)"
    elif "quantile_forest" in models:
        shap_model = models["quantile_forest"].model
        shap_model_label = "Quantile Random Forest"

    if shap_model is None:
        print("  [SKIP] No tree model available for SHAP analysis.")
        shap_result = None
    else:
        print(f"  Using {shap_model_label} for SHAP analysis")
        shap_result = compute_shap_values(
            shap_model, X_train, X_test, feature_cols, model_type=shap_model_type
        )

    importance = global_feature_importance(shap_result)
    if not importance.empty:
        print("\n  Top 10 Global Feature Importance:")
        for i, row in importance.head(10).iterrows():
            print(f"    {i+1}. {row['feature']}: {row['mean_abs_shap']:.1f}")

    risk_drivers = analyze_risk_drivers(
        shap_result,
        best_result.q10,
        best_result.q50,
    )

    # District comparison
    district_labels = df_test["district"].values if "district" in df_test.columns else np.array([])
    district_comparison = compare_districts(shap_result, district_labels)

    save_shap_plots(shap_result, OUTPUT_DIR / "plots")

    interp_report = generate_interpretability_report(
        importance, risk_drivers, district_comparison
    )
    interp_path = OUTPUT_DIR / "interpretability_report.md"
    interp_path.write_text(interp_report)
    print(f"  Interpretability report: {interp_path}")

    # === STEP 6: Decision Support Output ===
    print("\n" + "=" * 60)
    print("STEP 6: Decision-Support Output")
    print("=" * 60)

    # Compute per-district coverage for confidence scoring
    district_stats = {}
    if district_analysis is not None:
        for dist in district_analysis.index:
            district_stats[dist] = {
                "coverage": float(district_analysis.loc[dist, "coverage"]),
                "n_samples": int(district_analysis.loc[dist, "n_samples"]),
            }

    forecast_table = build_forecast_table(
        df_test.reset_index(drop=True),
        best_result,
        district_stats=district_stats,
    )

    forecast_csv_path = OUTPUT_DIR / "forecast_table.csv"
    forecast_table.to_csv(forecast_csv_path, index=False)
    print(f"  Forecast CSV: {forecast_csv_path}")

    report_path = generate_decision_report(
        forecast_table,
        model_name=best_name,
        output_path=OUTPUT_DIR / "decision_support_report.md",
    )
    print(f"  Decision support report: {report_path}")

    # Summary
    conf_counts = forecast_table["confidence"].value_counts()
    print(f"\n  Confidence distribution:")
    for level in ["HIGH", "MEDIUM", "LOW"]:
        print(f"    {level}: {conf_counts.get(level, 0)}")

    print("\n" + "=" * 60)
    print("Pipeline complete. All outputs in:", OUTPUT_DIR)
    print("=" * 60)

    return {
        "panel": panel,
        "models": models,
        "metrics": all_metrics,
        "best_model": best_name,
        "forecast_table": forecast_table,
    }

"""
Step 6: Decision-support output.

This module transforms raw model predictions into actionable intelligence
for commodity traders and procurement teams. The output is NOT just a number —
it is a structured risk assessment with confidence qualifiers.

Key principle: every prediction must be accompanied by:
1. A central estimate (median)
2. Downside/upside bounds (10th/90th quantile)
3. A confidence qualifier based on data quality and model reliability
4. Contextual notes explaining what could make this prediction wrong
"""
import numpy as np
import pandas as pd
from pathlib import Path
from src.models import PredictionResult


def _confidence_level(
    n_historical_years: int,
    has_lag_data: bool,
    max_weather_anomaly_zscore: float,
    model_coverage_for_district: float,
    district_eval_samples: int,
    interval_ratio: float,
    has_structural_break_flag: bool,
) -> tuple[str, float]:
    """
    Assign a confidence level to each prediction based on data quality signals.

    HIGH: Sufficient history, no missing data, normal weather conditions,
          model historically reliable for this district.
    MEDIUM: Some data gaps or moderate weather anomalies, but model has
            shown reasonable performance.
    LOW: Limited history, missing key features, extreme weather conditions,
         or model has performed poorly for this district.
    """
    # Hard guardrails first: these conditions imply forecasts should be treated
    # as low-trust regardless of other signals.
    if n_historical_years < 4:
        return "LOW", 0.0
    if district_eval_samples < 5:
        return "LOW", 0.0
    if model_coverage_for_district < 0.5:
        return "LOW", 0.0
    if interval_ratio > 1.5:
        return "LOW", 0.0
    if has_structural_break_flag:
        return "LOW", 0.0

    score = 0.0  # score in [0, 1]

    if n_historical_years >= 10:
        score += 0.3
    elif n_historical_years >= 5:
        score += 0.15

    if has_lag_data:
        score += 0.15

    if abs(max_weather_anomaly_zscore) < 1.0:
        score += 0.2
    elif abs(max_weather_anomaly_zscore) < 2.0:
        score += 0.1

    if model_coverage_for_district >= 0.7:
        score += 0.25
    elif model_coverage_for_district >= 0.5:
        score += 0.1

    if interval_ratio < 0.6:
        score += 0.1
    elif interval_ratio < 1.0:
        score += 0.05

    if score >= 0.75:
        return "HIGH", score
    elif score >= 0.4:
        return "MEDIUM", score
    else:
        return "LOW", score


def _generate_notes(
    confidence: str,
    max_weather_anomaly_zscore: float,
    n_historical_years: int,
    has_lag_data: bool,
    interval_width: float,
    median_yield: float,
    model_coverage_for_district: float,
    district_eval_samples: int,
    has_structural_break_flag: bool,
    interval_ratio: float,
) -> list[str]:
    """Generate contextual notes for a prediction."""
    notes = []

    if confidence == "LOW":
        notes.append(
            "LOW CONFIDENCE: This prediction has limited supporting data. "
            "Use with caution and cross-reference with local intelligence."
        )

    if abs(max_weather_anomaly_zscore) > 2.0:
        direction = "above" if max_weather_anomaly_zscore > 0 else "below"
        notes.append(
            f"Extreme weather anomaly detected: weather is {abs(max_weather_anomaly_zscore):.1f} "
            f"std devs {direction} historical district norms (max across temperature/"
            "precipitation/humidity). "
            "Model reliability degrades under out-of-distribution conditions."
        )

    if not has_lag_data:
        notes.append(
            "No prior-year yield data available for this district-crop combination. "
            "Lag features (a key predictor) are imputed, reducing reliability."
        )

    if n_historical_years < 5:
        notes.append(
            f"Only {n_historical_years} years of historical data available for this "
            "district-crop combination. Predictions for sparse series are less stable."
        )

    if district_eval_samples < 5:
        notes.append(
            f"District reliability estimate is based on only {district_eval_samples} "
            "test samples; coverage statistics are unstable."
        )

    if model_coverage_for_district < 0.7:
        notes.append(
            f"District-level historical coverage is {model_coverage_for_district:.0%}, "
            "below the desired 80% target."
        )

    if has_structural_break_flag:
        notes.append(
            "Potential structural break in area/yield dynamics detected from abrupt "
            "year-over-year changes. Forecast may reflect reporting shifts."
        )

    # Wide interval relative to median
    if median_yield > 0 and interval_ratio > 1.0:
        notes.append(
            "Prediction interval is very wide relative to the median forecast, "
            "indicating high structural uncertainty. Consider this a directional "
            "estimate rather than a precise forecast."
        )

    return notes


def build_forecast_table(
    df_test: pd.DataFrame,
    result: PredictionResult,
    district_stats: dict[str, dict[str, float]] | None = None,
) -> pd.DataFrame:
    """
    Build a structured forecast table with confidence qualifiers.
    """
    if district_stats is None:
        district_stats = {}

    forecasts = []
    for i in range(len(df_test)):
        row = df_test.iloc[i]
        q10, q50, q90 = float(result.q10[i]), float(result.q50[i]), float(result.q90[i])
        interval_width = q90 - q10

        dist = row.get("district", "unknown")
        dist_info = district_stats.get(dist, {})
        coverage = float(dist_info.get("coverage", 0.5))
        dist_n = int(dist_info.get("n_samples", 0))

        z_candidates = []
        for z_col in ["temperature_zscore", "precipitation_zscore", "humidity_zscore"]:
            z = row.get(z_col, np.nan)
            if not pd.isna(z):
                z_candidates.append(abs(float(z)))
        max_weather_zscore = max(z_candidates) if z_candidates else 0.0

        # Count historical years for this district-crop-season
        n_hist = row.get("_n_historical_years", 5)
        has_lag = not pd.isna(row.get("yield_lag1", np.nan))
        has_break_flag = bool(
            row.get("area_break_flag", 0) == 1 or row.get("yield_break_flag", 0) == 1
        )
        interval_ratio = (interval_width / max(abs(q50), 1.0))

        confidence, confidence_score = _confidence_level(
            n_historical_years=int(n_hist),
            has_lag_data=has_lag,
            max_weather_anomaly_zscore=float(max_weather_zscore),
            model_coverage_for_district=coverage,
            district_eval_samples=dist_n,
            interval_ratio=float(interval_ratio),
            has_structural_break_flag=has_break_flag,
        )

        notes = _generate_notes(
            confidence=confidence,
            max_weather_anomaly_zscore=float(max_weather_zscore),
            n_historical_years=int(n_hist),
            has_lag_data=has_lag,
            interval_width=interval_width,
            median_yield=q50,
            model_coverage_for_district=coverage,
            district_eval_samples=dist_n,
            has_structural_break_flag=has_break_flag,
            interval_ratio=float(interval_ratio),
        )

        forecasts.append({
            "district": dist,
            "crop": row.get("crop", "unknown"),
            "season": row.get("season", "unknown"),
            "year": int(row.get("year", 0)),
            "actual_yield": row.get("yield", np.nan),
            "forecast_lower_10pct": round(q10, 0),
            "forecast_median": round(q50, 0),
            "forecast_upper_90pct": round(q90, 0),
            "interval_width": round(interval_width, 0),
            "interval_ratio": round(interval_ratio, 2),
            "confidence_score": round(confidence_score * 100, 1),
            "confidence": confidence,
            "do_not_use_without_manual_review": confidence == "LOW",
            "notes": " | ".join(notes) if notes else "No flags.",
        })

    return pd.DataFrame(forecasts)


def generate_decision_report(
    forecast_table: pd.DataFrame,
    model_name: str,
    output_path: Path,
) -> str:
    """Generate a markdown decision-support report."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Crop Yield Forecast — Decision Support Report",
        "",
        f"**Model**: {model_name}",
        f"**Generated for**: {len(forecast_table)} district-crop-season-year combinations",
        "",
        "---",
        "",
        "## How to Read This Report",
        "",
        "Each row provides:",
        "- **Forecast Median**: Best single-point estimate of yield",
        "- **Lower (10th pct)**: Downside scenario — yield is unlikely to fall below this",
        "- **Upper (90th pct)**: Upside scenario — yield is unlikely to exceed this",
        "- **Interval Ratio**: (q90-q10)/median; high values indicate weak precision",
        "- **Confidence Score**: 0–100 heuristic from data depth, calibration, and stability checks",
        "- **Confidence**: HIGH / MEDIUM / LOW based on transparent guardrails",
        "- **Notes**: Specific flags about data quality or model limitations",
        "",
        "**This is NOT a guarantee.** These forecasts reflect historical patterns. "
        "Events not captured in the training data (new pests, policy changes, extreme "
        "climate events beyond historical range) will cause deviations.",
        "",
        "---",
        "",
    ]

    # Summary statistics
    conf_counts = forecast_table["confidence"].value_counts()
    lines.append("## Confidence Summary")
    lines.append("")
    for level in ["HIGH", "MEDIUM", "LOW"]:
        count = conf_counts.get(level, 0)
        pct = count / len(forecast_table) * 100 if len(forecast_table) > 0 else 0
        lines.append(f"- **{level}**: {count} forecasts ({pct:.0f}%)")

    lines += ["", "---", "", "## Forecast Table", ""]

    cols = [
        "district", "crop", "season", "year",
        "forecast_lower_10pct", "forecast_median", "forecast_upper_90pct",
        "interval_ratio", "confidence_score", "confidence",
        "do_not_use_without_manual_review",
    ]
    if "actual_yield" in forecast_table.columns:
        cols.insert(4, "actual_yield")

    lines.append(forecast_table[cols].to_markdown(index=False))

    # Flag high-risk items
    low_conf = forecast_table[forecast_table["confidence"] == "LOW"]
    med_conf = forecast_table[forecast_table["confidence"] == "MEDIUM"]

    if len(med_conf) > 0:
        lines += [
            "", "---", "",
            "## Medium-Confidence Forecasts — Use With Caution",
            "",
        ]
        for _, row in med_conf.iterrows():
            lines.append(
                f"- **{row['district']}** / {row['crop']} / {row['season']} {row['year']}: "
                f"{row['notes']}"
            )

    if len(low_conf) > 0:
        lines += [
            "", "---", "",
            "## Low-Confidence Forecasts — DO NOT USE WITHOUT MANUAL REVIEW",
            "",
        ]
        for _, row in low_conf.iterrows():
            lines.append(
                f"- **{row['district']}** / {row['crop']} / {row['season']} {row['year']}: "
                f"{row['notes']}"
            )

    text = "\n".join(lines) + "\n"
    output_path.write_text(text)
    return str(output_path)

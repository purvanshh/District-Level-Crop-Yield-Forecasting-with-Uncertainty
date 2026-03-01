"""
Step 1: Data loading, panel restructuring, validation, and quality reporting.

The raw CSV contains pre-encoded one-hot columns. This module reverses
that encoding to recover a clean panel format: (district, crop, season, year) → yield,
then runs validation checks and generates a data quality report.
"""
import pandas as pd
import numpy as np
from pathlib import Path
from src.config import (
    DATA_PATH, OUTPUT_DIR, DISTRICT_PREFIX, CROP_PREFIX,
    SOIL_PREFIX, SEASON_PREFIX, TARGET_COL, YEAR_COL,
)


def load_raw_data(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load the CSV, fixing BOM encoding, duplicate columns, and misspelled names."""
    df = pd.read_csv(path, encoding="utf-8-sig")
    df.columns = df.columns.str.strip()

    # The raw CSV has duplicate "Season:_Rabi" columns (one with trailing spaces).
    # The second column contains wheat's season flag. Merge them by taking the max.
    dup_mask = df.columns.duplicated(keep=False)
    if dup_mask.any():
        for col_name in df.columns[dup_mask].unique():
            dup_cols = df.loc[:, df.columns == col_name]
            merged = dup_cols.max(axis=1)
            df = df.loc[:, df.columns != col_name]
            df[col_name] = merged

    if "Precipitaion" in df.columns:
        df = df.rename(columns={"Precipitaion": "Precipitation"})
    return df


def _reverse_onehot(df: pd.DataFrame, prefix: str, new_col: str) -> pd.Series:
    """Recover a categorical column from its one-hot encoded representation."""
    ohe_cols = [c for c in df.columns if c.startswith(prefix)]
    if not ohe_cols:
        return pd.Series(["unknown"] * len(df), name=new_col)

    ohe_df = df[ohe_cols].copy()
    # idxmax across columns gives the column name with the highest value per row
    raw_labels = ohe_df.idxmax(axis=1)
    # Only assign when at least one column is 1; otherwise mark "unknown"
    has_any = ohe_df.max(axis=1) >= 1.0
    labels = raw_labels.str.replace(prefix, "", regex=False).str.strip()
    labels = labels.where(has_any, "unknown")
    return labels.rename(new_col).reset_index(drop=True)


def build_panel(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert one-hot encoded DataFrame to a clean panel format.
    Returns DataFrame with columns: district, crop, season, soil_type,
    year, area, yield, temperature, precipitation, humidity.
    """
    panel = pd.DataFrame()
    panel["district"] = _reverse_onehot(df, DISTRICT_PREFIX, "district")
    panel["crop"] = _reverse_onehot(df, CROP_PREFIX, "crop")
    panel["season"] = _reverse_onehot(df, SEASON_PREFIX, "season")
    panel["soil_type"] = _reverse_onehot(df, SOIL_PREFIX, "soil_type")

    panel["year"] = df[YEAR_COL].values
    panel["area"] = df["Area"].values
    panel["yield"] = df[TARGET_COL].values
    panel["temperature"] = df["Temperature"].values
    panel["precipitation"] = df["Precipitation"].values
    panel["humidity"] = df["Humidity"].values

    # Derived: yield per hectare gives a comparable, intensive measure across districts
    panel["yield_per_area"] = np.where(
        panel["area"] > 0, panel["yield"] / panel["area"], np.nan
    )

    panel = panel.sort_values(["district", "crop", "season", "year"]).reset_index(drop=True)
    return panel


def validate_data(panel: pd.DataFrame) -> dict:
    """
    Run validation checks on the panel data. Returns a dict of quality metrics.
    """
    report = {}

    # Basic shape
    report["n_rows"] = len(panel)
    report["n_districts"] = panel["district"].nunique()
    report["n_crops"] = panel["crop"].nunique()
    report["year_range"] = (int(panel["year"].min()), int(panel["year"].max()))
    report["districts"] = sorted(panel["district"].unique().tolist())
    report["crops"] = sorted(panel["crop"].unique().tolist())
    report["seasons"] = sorted(panel["season"].unique().tolist())

    # Missingness
    missing = panel.isnull().sum()
    report["missing_values"] = missing[missing > 0].to_dict()
    report["missing_pct"] = (panel.isnull().mean() * 100).round(2).to_dict()

    # Schema signature for basic schema-drift monitoring
    report["schema_signature"] = {
        col: str(dtype) for col, dtype in panel.dtypes.items()
    }

    # Duplicate key detection in panel index
    key_cols = ["district", "crop", "season", "year"]
    dup_keys = panel.duplicated(subset=key_cols).sum()
    report["duplicate_panel_keys"] = int(dup_keys)

    # Impossible value checks
    report["impossible_values"] = {
        "negative_yield": int((panel["yield"] < 0).sum()),
        "nonpositive_area": int((panel["area"] <= 0).sum()),
        "humidity_out_of_bounds": int(((panel["humidity"] < 0) | (panel["humidity"] > 100)).sum()),
        "temperature_out_of_bounds": int(((panel["temperature"] < -10) | (panel["temperature"] > 60)).sum()),
        "precipitation_negative": int((panel["precipitation"] < 0).sum()),
    }

    # Year coverage per district-crop
    coverage = (
        panel.groupby(["district", "crop"])["year"]
        .agg(["min", "max", "count", lambda x: sorted(x.unique().tolist())])
    )
    coverage.columns = ["year_min", "year_max", "n_years", "years_present"]
    report["coverage_summary"] = coverage

    # Missing years detection
    all_years = set(range(int(panel["year"].min()), int(panel["year"].max()) + 1))
    gaps = []
    for (dist, crop), grp in panel.groupby(["district", "crop"]):
        present = set(grp["year"].unique())
        missing_years = sorted(all_years - present)
        if missing_years:
            gaps.append({"district": dist, "crop": crop, "missing_years": missing_years})
    report["year_gaps"] = gaps

    # Impossible / suspicious yields
    suspicious = []
    for (dist, crop), grp in panel.groupby(["district", "crop"]):
        if len(grp) < 3:
            continue
        median_yield = grp["yield"].median()
        std_yield = grp["yield"].std()
        if std_yield == 0:
            continue
        outliers = grp[np.abs(grp["yield"] - median_yield) > 3 * std_yield]
        for _, row in outliers.iterrows():
            suspicious.append({
                "district": dist, "crop": crop, "year": int(row["year"]),
                "yield": row["yield"], "median": median_yield,
                "z_score": round((row["yield"] - median_yield) / std_yield, 2),
            })
    report["suspicious_yields"] = suspicious

    # Area magnitude shifts (same check for area column)
    area_shifts = []
    for (dist, crop), grp in panel.groupby(["district", "crop"]):
        if len(grp) < 3:
            continue
        median_area = grp["area"].median()
        std_area = grp["area"].std()
        if std_area == 0:
            continue
        outliers = grp[np.abs(grp["area"] - median_area) > 3 * std_area]
        for _, row in outliers.iterrows():
            area_shifts.append({
                "district": dist, "crop": crop, "year": int(row["year"]),
                "area": row["area"], "median_area": median_area,
            })
    report["area_magnitude_shifts"] = area_shifts

    # Distribution shift: compare first half vs second half of time series
    mid_year = (report["year_range"][0] + report["year_range"][1]) // 2
    first_half = panel[panel["year"] <= mid_year]["yield"]
    second_half = panel[panel["year"] > mid_year]["yield"]
    report["yield_distribution_shift"] = {
        "first_half_mean": round(first_half.mean(), 1),
        "first_half_std": round(first_half.std(), 1),
        "second_half_mean": round(second_half.mean(), 1),
        "second_half_std": round(second_half.std(), 1),
    }

    # Year-over-year median shifts to detect structural breaks/reporting changes
    by_year = panel.groupby("year").agg(
        median_area=("area", "median"),
        median_yield=("yield", "median"),
        median_yield_per_area=("yield_per_area", "median"),
    ).sort_index()
    yoy = by_year.pct_change().replace([np.inf, -np.inf], np.nan)
    drift_flags = []
    for y in yoy.index:
        area_change = yoy.loc[y, "median_area"]
        ypa_change = yoy.loc[y, "median_yield_per_area"]
        if pd.notna(area_change) and abs(area_change) > 0.5:
            drift_flags.append(
                f"Year {int(y)} median area shift {area_change:+.1%}"
            )
        if pd.notna(ypa_change) and abs(ypa_change) > 0.5:
            drift_flags.append(
                f"Year {int(y)} median yield/area shift {ypa_change:+.1%}"
            )
    report["yearly_structural_break_flags"] = drift_flags

    # Weather variable ranges (sanity checks)
    for col in ["temperature", "precipitation", "humidity"]:
        report[f"{col}_range"] = (
            round(panel[col].min(), 2), round(panel[col].max(), 2)
        )

    return report


def generate_quality_report(report: dict, output_path: Path = None) -> str:
    """Generate a markdown report from validation results."""
    if output_path is None:
        output_path = OUTPUT_DIR / "data_quality_report.md"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Data Quality Report",
        "",
        "## Dataset Overview",
        f"- **Rows**: {report['n_rows']}",
        f"- **Districts**: {report['n_districts']}",
        f"- **Crops**: {report['n_crops']}",
        f"- **Year range**: {report['year_range'][0]}–{report['year_range'][1]}",
        f"- **Districts**: {', '.join(report['districts'])}",
        f"- **Crops**: {', '.join(report['crops'])}",
        f"- **Seasons**: {', '.join(report['seasons'])}",
        "",
        "## Source & Limitations",
        "- **Source**: Government of Maharashtra crop statistics, combined with weather data",
        "  (likely from India Meteorological Department or API-sourced averages).",
        "- **Temporal resolution**: Annual (one record per district-crop-season-year).",
        "  Sub-annual weather aggregates (30/60/90-day) are NOT available in this dataset.",
        "- **Spatial resolution**: District-level. No sub-district or plot-level data.",
        "- **Weather data**: Single annual average for temperature, precipitation, humidity.",
        "  These are coarse proxies for the actual growing-season weather that drives yield.",
        "- **Soil type**: Categorical, assigned per record. No soil chemistry or moisture data.",
        "",
        "## Missingness",
    ]

    if report["missing_values"]:
        for col, count in report["missing_values"].items():
            pct = report["missing_pct"].get(col, 0)
            lines.append(f"- `{col}`: {count} missing ({pct}%)")
    else:
        lines.append("- No missing values detected in core columns.")

    lines += ["", "## Schema & Key Integrity"]
    lines.append(f"- Duplicate panel keys `(district, crop, season, year)`: {report['duplicate_panel_keys']}")
    lines.append("- Schema signature:")
    for col, dtype in report["schema_signature"].items():
        lines.append(f"  - `{col}`: `{dtype}`")

    lines += ["", "## Impossible Values Checks"]
    for k, v in report["impossible_values"].items():
        lines.append(f"- `{k}`: {v}")

    lines += ["", "## Year Gaps (Missing Years per District-Crop)"]
    if report["year_gaps"]:
        for gap in report["year_gaps"][:20]:
            lines.append(
                f"- **{gap['district']}** / {gap['crop']}: "
                f"missing years {gap['missing_years']}"
            )
        if len(report["year_gaps"]) > 20:
            lines.append(f"- ... and {len(report['year_gaps']) - 20} more groups with gaps.")
    else:
        lines.append("- No year gaps detected.")

    lines += ["", "## Suspicious Yields (|z-score| > 3)"]
    if report["suspicious_yields"]:
        for s in report["suspicious_yields"]:
            lines.append(
                f"- **{s['district']}** / {s['crop']} / {s['year']}: "
                f"yield={s['yield']:,.0f} (median={s['median']:,.0f}, z={s['z_score']})"
            )
    else:
        lines.append("- No extreme outlier yields detected at the 3-sigma level.")

    lines += ["", "## Area Magnitude Shifts"]
    if report["area_magnitude_shifts"]:
        for s in report["area_magnitude_shifts"]:
            lines.append(
                f"- **{s['district']}** / {s['crop']} / {s['year']}: "
                f"area={s['area']:,.0f} (median={s['median_area']:,.0f})"
            )
    else:
        lines.append("- No extreme area shifts detected.")

    lines += [
        "", "## Distribution Shift (First Half vs Second Half)",
        f"- First half (≤{(report['year_range'][0] + report['year_range'][1]) // 2}): "
        f"mean={report['yield_distribution_shift']['first_half_mean']:,.1f}, "
        f"std={report['yield_distribution_shift']['first_half_std']:,.1f}",
        f"- Second half: "
        f"mean={report['yield_distribution_shift']['second_half_mean']:,.1f}, "
        f"std={report['yield_distribution_shift']['second_half_std']:,.1f}",
    ]

    lines += ["", "## Yearly Structural Break Signals"]
    if report["yearly_structural_break_flags"]:
        for msg in report["yearly_structural_break_flags"]:
            lines.append(f"- {msg}")
    else:
        lines.append("- No major year-level structural break signals by median-change heuristic.")

    lines += [
        "", "## Weather Variable Ranges",
        f"- Temperature: {report['temperature_range'][0]}°C – {report['temperature_range'][1]}°C",
        f"- Precipitation: {report['precipitation_range'][0]} – {report['precipitation_range'][1]} mm",
        f"- Humidity: {report['humidity_range'][0]} – {report['humidity_range'][1]}%",
    ]

    lines += [
        "",
        "## Key Data Quality Concerns",
        "1. **Annual-level weather only**: The dataset contains single annual averages for "
        "temperature, precipitation, and humidity. True crop yield is driven by "
        "intra-seasonal weather patterns (e.g., drought during flowering). This is a "
        "fundamental limitation — the model cannot capture sub-annual weather effects.",
        "2. **Area/Yield units may be inconsistent**: Some district-year records show "
        "orders-of-magnitude differences in area and yield, suggesting possible unit "
        "changes or data entry errors (e.g., Ahmednagar 2007).",
        "3. **Year 2005 appears absent** from several district-crop series.",
        "4. **No independent validation data**: All data comes from a single source. "
        "Cross-referencing with ICRISAT or FAO data is recommended.",
        "5. **Small sample size**: ~1,345 records across 30 districts × 3 crops × 18 years "
        "means many district-crop combinations have very few observations, limiting "
        "the reliability of district-specific predictions.",
    ]

    text = "\n".join(lines) + "\n"
    output_path.write_text(text)
    return str(output_path)

"""
Step 2: Feature engineering for crop yield forecasting.

Each feature is motivated by agricultural domain knowledge and documented
with its rationale. Features are computed on the panel-format data.
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder


def add_lagged_yields(df: pd.DataFrame) -> pd.DataFrame:
    """
    Lag features: yield at t-1 and t-2 for the same district-crop-season group.

    Rationale: Yield autocorrelation captures persistent soil health, farming
    practices, and infrastructure effects. A district that yielded well last
    year is likely (but not certain) to yield well this year.
    """
    df = df.sort_values(["district", "crop", "season", "year"]).copy()
    group_key = ["district", "crop", "season"]

    df["yield_lag1"] = df.groupby(group_key)["yield"].shift(1)
    df["yield_lag2"] = df.groupby(group_key)["yield"].shift(2)

    df["yield_per_area_lag1"] = df.groupby(group_key)["yield_per_area"].shift(1)

    return df


def add_weather_anomalies(df: pd.DataFrame) -> pd.DataFrame:
    """
    Weather anomaly features: deviation of this year's weather from the
    district's long-term average.

    Rationale: Absolute weather values vary by district due to geography.
    What matters for yield deviation is whether this year was wetter/hotter/drier
    *than normal* for this district. A 25°C mean temperature is normal for
    Nagpur but anomalously cool for Solapur.
    """
    # IMPORTANT: use only prior years for anomaly baselines to avoid
    # temporal leakage (no future statistics in current-year features).
    df = df.sort_values(["district", "year"]).copy()
    for col in ["temperature", "precipitation", "humidity"]:
        district_mean = df.groupby("district")[col].transform(
            lambda x: x.shift(1).expanding().mean()
        )
        district_std = df.groupby("district")[col].transform(
            lambda x: x.shift(1).expanding().std()
        ).replace(0, np.nan)

        df[f"{col}_anomaly"] = df[col] - district_mean
        df[f"{col}_zscore"] = (df[col] - district_mean) / district_std

    return df


def add_weather_interactions(df: pd.DataFrame) -> pd.DataFrame:
    """
    Interaction features capturing joint weather effects.

    Rationale: Crop stress is non-linear. High temperature with low rainfall
    causes drought stress; high temperature with high humidity creates
    disease-favorable conditions. These interactions are hard for linear
    models to capture and help tree models split more efficiently.
    """
    df["temp_x_precip"] = df["temperature"] * df["precipitation"]
    df["temp_x_humidity"] = df["temperature"] * df["humidity"]

    # Aridity proxy: high temp + low precip = dry stress
    df["aridity_index"] = np.where(
        df["precipitation"] > 0,
        df["temperature"] / df["precipitation"],
        df["temperature"] * 10,  # cap for zero-precip case
    )

    return df


def add_yield_trend_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Trend and volatility features for historical yield.

    Rationale: Districts with improving yields (technology adoption, irrigation)
    behave differently from stagnating ones. Yield volatility indicates
    climate vulnerability — a high-CV district is riskier.
    """
    group_key = ["district", "crop", "season"]

    # Expanding mean and std up to the previous year (no leakage)
    df = df.sort_values(group_key + ["year"])
    df["yield_expanding_mean"] = (
        df.groupby(group_key)["yield"]
        .transform(lambda x: x.shift(1).expanding().mean())
    )
    df["yield_expanding_std"] = (
        df.groupby(group_key)["yield"]
        .transform(lambda x: x.shift(1).expanding().std())
    )

    # Coefficient of variation: high CV = high risk
    df["yield_cv"] = np.where(
        df["yield_expanding_mean"] > 0,
        df["yield_expanding_std"] / df["yield_expanding_mean"],
        np.nan,
    )

    # Year-over-year yield change LAGGED by 1: (yield[t-1] - yield[t-2]).
    # Using yield[t] - yield[t-1] would leak the target into features.
    df["yield_yoy_change"] = df.groupby(group_key)["yield"].transform(
        lambda x: x.diff().shift(1)
    )

    return df


def add_temporal_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Temporal features.

    Rationale: A linear year trend captures technology/infrastructure
    improvement over time. Encoding season as binary captures the fundamentally
    different growing conditions of Kharif (monsoon) vs Rabi (winter).
    """
    df["year_normalized"] = (df["year"] - df["year"].min()) / max(
        df["year"].max() - df["year"].min(), 1
    )
    df["is_kharif"] = (df["season"] == "Kharif").astype(int)

    return df


def add_structural_break_flags(df: pd.DataFrame) -> pd.DataFrame:
    """
    Flag abrupt year-over-year changes that often indicate reporting shifts,
    unit changes, or one-off shocks rather than gradual agronomic variation.
    """
    df = df.sort_values(["district", "crop", "season", "year"]).copy()
    group_key = ["district", "crop", "season"]

    prev_area = df.groupby(group_key)["area"].shift(1)
    prev_yield = df.groupby(group_key)["yield"].shift(1)

    area_ratio = np.where(prev_area > 0, df["area"] / prev_area, np.nan)
    yield_ratio = np.where(prev_yield > 0, df["yield"] / prev_yield, np.nan)

    df["area_break_flag"] = (
        (area_ratio >= 3.0) | (area_ratio <= (1.0 / 3.0))
    ).astype(int)
    df["yield_break_flag"] = (
        (yield_ratio >= 3.0) | (yield_ratio <= (1.0 / 3.0))
    ).astype(int)

    return df


def add_missingness_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """
    Flags indicating where upstream data was missing or imputed.

    Rationale: Missingness is informative — districts with missing weather
    data may have less reliable meteorological infrastructure, which
    correlates with agricultural development. These flags let the model
    down-weight predictions where inputs are uncertain.
    """
    for col in [
        "temperature", "precipitation", "humidity",
        "temperature_anomaly", "precipitation_anomaly", "humidity_anomaly",
        "temperature_zscore", "precipitation_zscore", "humidity_zscore",
        "yield_lag1", "yield_lag2",
    ]:
        if col in df.columns:
            df[f"{col}_missing"] = df[col].isnull().astype(int)

    return df


def encode_categoricals(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Label-encode categorical columns for tree-based models.
    Returns the encoded DataFrame and a dict of LabelEncoder objects.
    """
    encoders = {}
    for col in ["district", "crop", "season", "soil_type"]:
        le = LabelEncoder()
        df[f"{col}_encoded"] = le.fit_transform(df[col].astype(str))
        encoders[col] = le
    return df, encoders


def engineer_features(panel: pd.DataFrame) -> tuple[pd.DataFrame, dict, list]:
    """
    Full feature engineering pipeline. Returns:
    - engineered DataFrame
    - dict of label encoders
    - list of feature column names for modeling
    """
    df = panel.copy()

    df = add_lagged_yields(df)
    df = add_weather_anomalies(df)
    df = add_weather_interactions(df)
    df = add_yield_trend_features(df)
    df = add_temporal_features(df)
    df = add_structural_break_flags(df)
    df = add_missingness_indicators(df)
    df, encoders = encode_categoricals(df)

    feature_cols = [
        # Core measurements
        "area", "temperature", "precipitation", "humidity",
        # Encoded categoricals
        "district_encoded", "crop_encoded", "season_encoded", "soil_type_encoded",
        # Lag features
        "yield_lag1", "yield_lag2", "yield_per_area_lag1",
        # Weather anomalies
        "temperature_anomaly", "precipitation_anomaly", "humidity_anomaly",
        "temperature_zscore", "precipitation_zscore", "humidity_zscore",
        # Weather interactions
        "temp_x_precip", "temp_x_humidity", "aridity_index",
        # Yield history
        "yield_expanding_mean", "yield_expanding_std", "yield_cv",
        "yield_yoy_change",
        # Temporal
        "year_normalized",
        # Structural break flags
        "area_break_flag", "yield_break_flag",
        # Missingness
        "temperature_zscore_missing", "precipitation_zscore_missing",
        "humidity_zscore_missing",
        "yield_lag1_missing", "yield_lag2_missing",
    ]

    feature_cols = [c for c in feature_cols if c in df.columns]

    return df, encoders, feature_cols

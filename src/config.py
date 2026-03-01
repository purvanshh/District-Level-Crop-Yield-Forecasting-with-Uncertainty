"""
Configuration constants for the crop yield forecasting pipeline.
"""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "Final_Data.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
MODEL_DIR = PROJECT_ROOT / "trained_models"

QUANTILES = [0.1, 0.5, 0.9]

DISTRICT_PREFIX = "District:_"
CROP_PREFIX = "Crop:_"
SOIL_PREFIX = "Soil_type:_"
SEASON_PREFIX = "Season:_"

TARGET_COL = "Yield"
YEAR_COL = "Crop_Year"

TEMPORAL_SPLIT_YEAR = 2011  # Train: <=2011, Test: >2011

MODEL_PARAMS = {
    "quantile_forest": {
        "n_estimators": 300,
        "min_samples_leaf": 5,
        "max_features": "sqrt",
        "random_state": 42,
    },
    "xgboost": {
        "n_estimators": 300,
        "max_depth": 6,
        "learning_rate": 0.05,
        "subsample": 0.8,
        "colsample_bytree": 0.8,
        "random_state": 42,
    },
    "bayesian_ridge": {
        "max_iter": 500,
        "tol": 1e-4,
    },
}

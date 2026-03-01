"""
Step 3: Modeling with uncertainty estimation.

Three model families, each producing median predictions and prediction intervals:

1. Quantile Random Forest — directly estimates conditional quantiles by
   retaining the full distribution of leaf-node training responses.
   Well-suited for tabular data with non-linear relationships and
   heteroscedastic noise (uncertainty varies by input region).

2. XGBoost with quantile (pinball) loss — gradient-boosted trees optimized
   for each quantile separately. More flexible than RF due to sequential
   boosting but potentially more prone to overfitting on small data.

3. Bayesian Ridge Regression — a linear baseline with closed-form posterior
   uncertainty. Provides well-calibrated intervals when the true relationship
   is approximately linear. Serves as a sanity check: if a linear model's
   intervals are better calibrated, the tree models may be overfitting.
"""
import numpy as np
import pandas as pd
from dataclasses import dataclass, field
from sklearn.linear_model import BayesianRidge
from sklearn.preprocessing import StandardScaler
from scipy import stats
from src.config import MODEL_PARAMS, QUANTILES

try:
    from quantile_forest import RandomForestQuantileRegressor
    HAS_QUANTILE_FOREST = True
except ImportError:
    from sklearn.ensemble import RandomForestRegressor
    HAS_QUANTILE_FOREST = False

try:
    import xgboost as xgb
    HAS_XGBOOST = True
except Exception:
    HAS_XGBOOST = False


@dataclass
class PredictionResult:
    """Container for predictions with uncertainty bounds."""
    q10: np.ndarray
    q50: np.ndarray
    q90: np.ndarray
    model_name: str
    extra: dict = field(default_factory=dict)

    def __post_init__(self):
        # Yield cannot be negative — clamp all quantiles at zero
        self.q10 = np.maximum(self.q10, 0)
        self.q50 = np.maximum(self.q50, 0)
        self.q90 = np.maximum(self.q90, 0)


class QuantileForestModel:
    """
    Quantile Random Forest.

    Why this model: Random forests are robust to noise, handle mixed feature
    types naturally, require minimal tuning, and the quantile variant provides
    non-parametric prediction intervals without distributional assumptions.
    This is critical for crop yield where the error distribution may be
    skewed (drought years produce asymmetric downside risk).
    """

    def __init__(self, params: dict = None):
        p = params or MODEL_PARAMS["quantile_forest"]
        if HAS_QUANTILE_FOREST:
            self.model = RandomForestQuantileRegressor(**p)
        else:
            self.model = RandomForestRegressor(**p)
        self.name = "Quantile Random Forest"

    def fit(self, X: np.ndarray, y: np.ndarray):
        self.model.fit(X, y)
        return self

    def predict(self, X: np.ndarray) -> PredictionResult:
        if HAS_QUANTILE_FOREST:
            preds = self.model.predict(X, quantiles=QUANTILES)
            return PredictionResult(
                q10=preds[:, 0], q50=preds[:, 1], q90=preds[:, 2],
                model_name=self.name,
            )
        else:
            # Fallback: extract quantiles from individual tree predictions
            tree_preds = np.array([t.predict(X) for t in self.model.estimators_])
            return PredictionResult(
                q10=np.percentile(tree_preds, 10, axis=0),
                q50=np.percentile(tree_preds, 50, axis=0),
                q90=np.percentile(tree_preds, 90, axis=0),
                model_name=self.name,
            )


class XGBoostQuantileModel:
    """
    XGBoost with quantile (pinball) loss.

    Why this model: Boosting captures complex non-linear patterns through
    sequential residual fitting. Training separate models per quantile
    allows each to focus on different parts of the conditional distribution.
    XGBoost's regularization (max_depth, subsample) helps with our small
    dataset, and its feature importance aligns well with SHAP analysis.
    """

    def __init__(self, params: dict = None):
        self.base_params = params or MODEL_PARAMS["xgboost"]
        self.models = {}
        self.name = "XGBoost Quantile"

    def fit(self, X: np.ndarray, y: np.ndarray):
        if not HAS_XGBOOST:
            raise ImportError("xgboost is required for XGBoostQuantileModel")

        for q in QUANTILES:
            p = self.base_params.copy()
            rs = p.pop("random_state", 42)
            model = xgb.XGBRegressor(
                objective="reg:quantileerror",
                quantile_alpha=q,
                random_state=rs,
                **p,
            )
            model.fit(X, y, verbose=False)
            self.models[q] = model
        return self

    def predict(self, X: np.ndarray) -> PredictionResult:
        preds = {q: self.models[q].predict(X) for q in QUANTILES}
        return PredictionResult(
            q10=preds[0.1], q50=preds[0.5], q90=preds[0.9],
            model_name=self.name,
        )


class BayesianRegressionModel:
    """
    Bayesian Ridge Regression baseline.

    Why this model: Provides analytically tractable posterior uncertainty
    through conjugate priors on regression weights. The resulting prediction
    intervals are guaranteed to be well-calibrated when the linear assumption
    holds. By comparing its interval calibration against the tree models,
    we can assess whether non-linear modeling is actually improving
    uncertainty quantification, not just point accuracy.
    """

    def __init__(self, params: dict = None):
        p = params or MODEL_PARAMS["bayesian_ridge"]
        self.model = BayesianRidge(**p)
        self.scaler = StandardScaler()
        self.name = "Bayesian Ridge"

    def fit(self, X: np.ndarray, y: np.ndarray):
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled, y)
        return self

    def predict(self, X: np.ndarray) -> PredictionResult:
        X_scaled = self.scaler.transform(X)
        y_pred, y_std = self.model.predict(X_scaled, return_std=True)

        # Quantiles from the predictive normal distribution
        q10 = y_pred + stats.norm.ppf(0.1) * y_std
        q50 = y_pred
        q90 = y_pred + stats.norm.ppf(0.9) * y_std

        return PredictionResult(
            q10=q10, q50=q50, q90=q90,
            model_name=self.name,
            extra={"y_std": y_std},
        )


def train_all_models(
    X_train: np.ndarray, y_train: np.ndarray
) -> dict[str, object]:
    """Train all three model families. Returns dict of model_name → model."""
    models = {}

    print("  Training Quantile Random Forest...")
    qrf = QuantileForestModel()
    qrf.fit(X_train, y_train)
    models["quantile_forest"] = qrf

    if HAS_XGBOOST:
        print("  Training XGBoost Quantile models (3 quantiles)...")
        xgb_model = XGBoostQuantileModel()
        xgb_model.fit(X_train, y_train)
        models["xgboost"] = xgb_model
    else:
        print("  [SKIP] XGBoost not installed.")

    print("  Training Bayesian Ridge Regression...")
    bayes = BayesianRegressionModel()
    bayes.fit(X_train, y_train)
    models["bayesian_ridge"] = bayes

    return models

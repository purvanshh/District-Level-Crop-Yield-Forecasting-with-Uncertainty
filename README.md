# District-Level Crop Yield Forecasting with Uncertainty Estimation

A decision-support pipeline for forecasting crop yield at the district level in Maharashtra, India, with calibrated uncertainty bounds and data quality monitoring. Built for commodity trading and agricultural procurement teams who need to understand not just *what* yield to expect, but *how much to trust that estimate*.

## Problem Framing

Commodity traders and agricultural procurement teams make sourcing decisions months before harvest. These decisions require yield estimates — but a single number is dangerous. What matters is:

- **Central tendency**: What yield is most likely?
- **Downside risk**: How bad could it get? (drives hedging decisions)
- **Confidence**: Should I trust this forecast for this district, or seek ground truth?

This pipeline produces all three: a median forecast, an 80% prediction interval (10th and 90th percentiles), and a confidence qualifier (HIGH / MEDIUM / LOW) based on transparent guardrails (history depth, district calibration, interval sharpness, and structural-break flags). LOW confidence outputs are explicitly marked `do_not_use_without_manual_review`.

## Data Sources & Limitations

### Source

Government of Maharashtra crop production statistics (~1,345 records), covering:

- **30 districts** across Maharashtra
- **3 major cereals**: Jowar (sorghum), Bajra (pearl millet), Wheat
- **2 seasons**: Kharif (monsoon, Jun–Oct), Rabi (winter, Nov–Mar)
- **Years**: 1997–2014

Weather data (temperature, precipitation, humidity) is embedded as annual district-level averages — likely sourced from India Meteorological Department or weather APIs.

### Critical Limitations

1. **Annual-level weather only.** The dataset contains one temperature, precipitation, and humidity value per district-year. Real crop yield is driven by intra-seasonal weather: a 2-week drought during flowering can devastate yield even if annual rainfall is normal. This is the single largest limitation — the model cannot capture sub-annual weather effects.

2. **Small sample size.** ~1,345 rows across 30 districts x 3 crops x 18 years means many district-crop combinations have fewer than 15 observations. This limits the ability to learn district-specific patterns.

3. **Data quality issues.** Year 2007 shows order-of-magnitude drops in area and yield for many districts (likely a unit or reporting change). Year 2005 is missing from most Jowar series. 8 records have yield values more than 3 standard deviations from their group median.

4. **No independent validation.** All data comes from a single source. Cross-referencing with ICRISAT district-level data, ICAR crop cutting experiments, or FAO statistics is recommended before operational use.

5. **Yield is total production, not per-hectare.** The "Yield" column represents total crop production (in tonnes), not tonnes/hectare. This means area is the dominant predictor — larger sown area mechanically produces more total output. For per-hectare analysis, use the derived `yield_per_area` field.

## Modeling Choices & Trade-offs

### Feature Engineering

| Feature Category | Features | Rationale |
|---|---|---|
| **Lagged yield** | yield_lag1, yield_lag2, yield_per_area_lag1 | Yield is autocorrelated — soil health, farming practices, and infrastructure persist year-to-year |
| **Weather anomalies** | temperature_anomaly, precipitation_zscore, humidity_zscore | Absolute weather varies by district geography; *deviation from normal* is what matters for yield |
| **Weather interactions** | temp_x_precip, aridity_index | Drought stress is non-linear: high temp + low rain is worse than either alone |
| **Yield history** | yield_expanding_mean, yield_expanding_std, yield_cv | Districts with volatile yields are inherently riskier; expanding stats avoid data leakage |
| **Temporal** | year_normalized, is_kharif | Captures technology/infrastructure trends and fundamental seasonal differences |
| **Missingness** | yield_lag1_missing, yield_lag2_missing | Missing history is informative — flags districts with sparse data |

### Models

| Model | Purpose | Strengths | Weaknesses |
|---|---|---|---|
| **Quantile Random Forest** | Primary forecast model | Non-parametric intervals, robust to noise, handles heteroscedastic uncertainty naturally | Can over-cover (intervals wider than necessary), slower for large datasets |
| **XGBoost (quantile loss)** | Comparison model | Best point accuracy, flexible non-linear learning | Under-covers at 80% level (PICP=0.49), each quantile trained separately |
| **Bayesian Ridge** | Calibration baseline | Analytically tractable uncertainty, well-calibrated when linearity holds | Poor MAPE (360%) due to linear assumptions on non-linear data, struggles with small-yield crops |

### Why Not Deep Learning?

With ~1,345 records and 28 features, deep learning is not justified:
- No spatial structure to exploit with CNNs
- No sub-annual temporal resolution for RNNs/LSTMs
- Tree-based models consistently outperform neural networks on small tabular datasets ([Grinsztajn et al., 2022](https://arxiv.org/abs/2207.08815))

### Train/Test Split

Temporal split at year 2011: train on 1997–2011, test on 2012–2014. This prevents data leakage from future observations and evaluates the model's ability to generalize forward in time — the actual use case.

## Evaluation Results

| Model | RMSE | MAE | WAPE | MAPE | PICP (80%) | PINAW |
|---|---|---|---|---|---|---|
| Quantile Random Forest | 29,798 | 16,062 | 34.7% | 68.7% | **0.923** | 0.178 |
| XGBoost Quantile | 26,824 | 14,975 | 32.4% | 65.1% | 0.550 | 0.082 |
| Bayesian Ridge | 31,363 | 21,442 | 46.4% | 368.2% | 0.818 | 0.171 |

**Selected model: Quantile Random Forest** — because decision-support prioritizes calibrated risk bounds over raw point accuracy. XGBoost is sharper but severely under-covers (55% coverage for a nominal 80% interval), which is unsafe for downside-risk planning.

Additional evaluation views in `outputs/evaluation_report.md`:
- uncertainty by **season**, **crop**, and **district**
- error by **actual yield decile**
- uncertainty by **data-depth regime** (low vs high historical years)
- interval reliability by **predicted-width bins**

### Key Interpretability Findings (SHAP)

Top yield drivers (XGBoost median model, TreeExplainer):

1. **Area** — Dominant predictor because yield is total production
2. **yield_expanding_mean** — Historical average yield anchors expectations
3. **yield_per_area_lag1** — Prior year productivity per unit area
4. **yield_lag1** — Autoregressive signal from last year
5. **yield_expanding_std** — Historical volatility indicates structural risk

Weather features (temperature, precipitation) rank lower, reflecting the limitation of annual-level weather data.

## Failure Modes & Assumptions

### The model will fail when:

- **New pests or diseases** emerge (not captured in historical data)
- **Policy changes** alter cropping patterns (e.g., minimum support price changes, irrigation projects)
- **Climate extremes** exceed the 1997–2014 historical range (the model extrapolates poorly)
- **Area reporting changes** — if area is reported in different units (hectares vs acres), predictions will be wrong
- **The target district-crop has fewer than 5 years of history** — insufficient data for reliable pattern learning

### The model assumes:

- Past yield patterns are predictive of future yield (stationarity)
- Annual average weather is a sufficient proxy for growing-season conditions (it often is not)
- Soil type, once assigned, does not change over time
- The relationship between features and yield is stable across the forecast period

### What the model CANNOT do:

- Predict yield for crops or districts outside the training data
- Forecast yields under unprecedented climate conditions
- Replace ground-truth crop cutting experiments
- Account for within-district spatial heterogeneity
- Provide reliable forecasts more than 1 year ahead

## Project Structure

```
.
├── run_pipeline.py              # Entry point — runs the full pipeline
├── requirements.txt             # Python dependencies
├── Final_Data.csv               # Raw dataset (Maharashtra crop data)
├── src/
│   ├── config.py                # Configuration constants
│   ├── data_audit.py            # Step 1: Data loading, validation, quality report
│   ├── feature_engineering.py   # Step 2: Feature engineering with rationale
│   ├── models.py                # Step 3: Quantile RF, XGBoost, Bayesian Ridge
│   ├── evaluation.py            # Step 4: RMSE, MAE, PICP, PINAW, group analysis
│   ├── interpretability.py      # Step 5: SHAP analysis and risk drivers
│   ├── decision_support.py      # Step 6: Forecast reports with confidence
│   └── pipeline.py              # Orchestrator
├── outputs/                     # Generated by pipeline
│   ├── data_quality_report.md
│   ├── evaluation_report.md
│   ├── stress_test_report.md
│   ├── interpretability_report.md
│   ├── decision_support_report.md
│   ├── forecast_table.csv
│   ├── panel_data.csv
│   └── plots/
│       ├── shap_summary.png
│       └── shap_importance_bar.png
└── (legacy files)
    ├── RF_predict.py            # Original prediction script
    ├── index.php, predict.php   # Original web app
    └── RF_Model, RF_model_Py3   # Original pickled models
```

## Usage

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# On macOS, XGBoost requires OpenMP:
brew install libomp

# Run the full pipeline
python run_pipeline.py
```

All outputs are written to `outputs/`. The decision support report (`outputs/decision_support_report.md`) is the primary deliverable.

## Extending This Pipeline

To improve this system for production use:

1. **Acquire sub-annual weather data** — Monthly or dekadal (10-day) rainfall and temperature from IMD or ERA5 reanalysis would dramatically improve feature engineering (30/60/90-day rolling aggregates, growing degree days, drought indices).

2. **Add remote sensing features** — NDVI (vegetation index) from MODIS/Sentinel provides a direct measure of crop health before harvest.

3. **Cross-reference with ICRISAT/FAO data** — Independent yield data sources for validation.

4. **Implement online learning** — As new years of data become available, retrain models incrementally.

5. **Add district-level covariates** — Irrigation coverage, fertilizer usage, area under HYV seeds from district statistical handbooks.

## Authors

**Purvansh Sahu** — [@purvanshh](https://github.com/purvanshh)

Pipeline refactoring: Production-quality forecasting system with uncertainty estimation.

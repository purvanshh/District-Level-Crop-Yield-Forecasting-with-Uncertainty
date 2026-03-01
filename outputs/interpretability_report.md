# Model Interpretability Report

## Global Feature Importance (Mean |SHAP|)

| Rank | Feature | Mean |SHAP| | Direction (mean SHAP) |
|------|---------|-------------|----------------------|
| 1 | area | 28167.3 | +2207.0 |
| 2 | yield_expanding_mean | 7028.5 | -68.6 |
| 3 | yield_lag1 | 4063.1 | -758.0 |
| 4 | yield_per_area_lag1 | 2835.7 | +721.5 |
| 5 | yield_expanding_std | 2727.9 | +858.3 |
| 6 | crop_encoded | 1601.0 | -189.7 |
| 7 | yield_yoy_change | 1106.0 | -20.9 |
| 8 | yield_cv | 960.1 | +867.2 |
| 9 | year_normalized | 918.1 | -617.1 |
| 10 | temperature_anomaly | 899.1 | -210.1 |
| 11 | temperature_zscore | 612.2 | -66.3 |
| 12 | yield_lag2 | 586.5 | -1.2 |
| 13 | temperature | 576.5 | -35.9 |
| 14 | precipitation_anomaly | 532.2 | +146.2 |
| 15 | aridity_index | 440.0 | +88.4 |

## Downside Risk Drivers

Features most associated with low-yield outcomes (negative SHAP = pushes yield down):

| Feature | Mean SHAP (high-risk samples) |
|---------|------------------------------|
| year_normalized | -2710.8 |
| crop_encoded | -1182.9 |
| temperature_anomaly | -362.7 |
| yield_lag2 | -332.0 |
| yield_per_area_lag1 | -281.1 |
| humidity_anomaly | -176.7 |
| humidity | -156.7 |
| precipitation_zscore | -101.0 |
| temperature_zscore | -49.3 |
| temperature | -38.1 |

## Grouped Importance (for correlated features)

| group               |   mean_abs_shap |
|:--------------------|----------------:|
| Area                |        28167.3  |
| Yield History       |        20103.1  |
| Weather             |         4906.75 |
| Categorical Context |         2095.35 |
| Temporal            |          918.14 |

## Feature Importance by District

- **AHMEDNAGAR**: area (62165.48), yield_expanding_mean (18107.87), yield_expanding_std (11972.73), year_normalized (6064.19), yield_lag1 (5027.45)
- **AKOLA**: area (24736.85), yield_expanding_mean (5341.58), yield_lag1 (3340.24), yield_per_area_lag1 (2932.07), yield_expanding_std (1172.72)
- **AMRAVATI**: area (19308.29), yield_expanding_mean (4341.3), yield_lag1 (3901.76), yield_per_area_lag1 (3589.58), crop_encoded (1352.39)
- **AURANGABAD**: area (17736.66), yield_expanding_mean (6982.49), yield_lag1 (3369.25), yield_per_area_lag1 (3133.5), crop_encoded (2461.97)
- **BEED**: area (45012.72), yield_expanding_mean (11536.06), yield_lag1 (5305.43), crop_encoded (2813.01), yield_yoy_change (1820.93)
- **BHANDARA**: area (21104.87), yield_expanding_mean (6370.75), yield_lag1 (4035.23), yield_expanding_std (2018.95), yield_per_area_lag1 (1031.73)
- **BULDHANA**: area (24954.7), yield_expanding_mean (5690.87), yield_lag1 (4310.29), yield_per_area_lag1 (2223.38), crop_encoded (1567.31)
- **CHANDRAPUR**: area (20399.59), yield_expanding_mean (5705.8), yield_lag1 (4054.72), yield_expanding_std (1359.25), yield_per_area_lag1 (1319.53)
- **DHULE**: area (23461.08), yield_expanding_mean (7119.39), yield_lag1 (5572.09), yield_per_area_lag1 (3863.46), crop_encoded (2311.96)
- **GADCHIROLI**: area (30519.29), yield_expanding_mean (9659.52), yield_lag1 (4755.35), yield_expanding_std (1891.22), yield_yoy_change (784.89)
- **GONDIA**: area (30707.08), yield_expanding_mean (8945.29), yield_lag1 (4835.33), yield_per_area_lag1 (1062.11), yield_yoy_change (954.05)
- **HINGOLI**: area (20257.48), yield_lag1 (3381.9), yield_expanding_mean (3310.72), yield_per_area_lag1 (2815.36), crop_encoded (1934.29)
- **JALGAON**: area (17442.32), yield_per_area_lag1 (5029.45), yield_lag1 (1975.32), crop_encoded (1224.94), yield_expanding_mean (997.51)
- **JALNA**: area (28222.71), yield_expanding_mean (4165.98), yield_lag1 (3117.34), yield_per_area_lag1 (2024.59), crop_encoded (1612.86)
- **KOLHAPUR**: area (21184.49), yield_per_area_lag1 (5807.52), yield_expanding_mean (5691.29), yield_lag1 (2801.55), yield_expanding_std (2123.35)
- **LATUR**: area (14965.7), yield_expanding_mean (5649.66), yield_lag1 (3186.41), yield_per_area_lag1 (2325.51), yield_expanding_std (1868.01)
- **NAGPUR**: area (35394.91), yield_expanding_mean (5459.84), yield_lag1 (5278.11), crop_encoded (3278.14), yield_per_area_lag1 (2868.2)
- **NANDED**: area (6730.82), yield_lag1 (3005.41), yield_per_area_lag1 (2864.21), yield_expanding_mean (2338.36), yield_expanding_std (1613.73)
- **NANDURBAR**: area (19184.28), yield_expanding_mean (4747.96), yield_per_area_lag1 (3817.27), yield_lag1 (2498.28), crop_encoded (1282.04)
- **NASHIK**: area (33569.8), yield_expanding_mean (11794.3), yield_expanding_std (7637.65), yield_lag1 (5264.98), yield_per_area_lag1 (2772.45)
- **OSMANABAD**: area (35012.47), yield_expanding_mean (10377.82), yield_expanding_std (5251.49), yield_lag1 (4433.25), yield_per_area_lag1 (2556.31)
- **PARBHANI**: area (38057.18), yield_expanding_mean (7592.85), yield_lag1 (4711.93), yield_per_area_lag1 (2365.75), crop_encoded (1507.48)
- **PUNE**: area (34572.32), yield_expanding_mean (9887.72), yield_expanding_std (7255.36), yield_lag1 (4628.41), yield_per_area_lag1 (3659.86)
- **SANGLI**: area (31281.09), yield_per_area_lag1 (4220.87), yield_lag1 (3250.06), yield_expanding_mean (2522.98), crop_encoded (2011.03)
- **SATARA**: area (19777.05), yield_lag1 (4270.64), yield_expanding_mean (3898.72), yield_per_area_lag1 (3848.83), crop_encoded (2362.08)
- **SOLAPUR**: area (55164.59), yield_expanding_mean (9738.81), yield_expanding_std (9237.83), yield_lag1 (5738.12), year_normalized (3439.3)
- **WARDHA**: area (22603.14), yield_expanding_mean (6566.78), yield_lag1 (2662.9), yield_per_area_lag1 (2579.51), yield_expanding_std (1385.82)
- **WASHIM**: area (21593.6), yield_expanding_mean (7787.31), yield_lag1 (4610.67), yield_per_area_lag1 (1997.75), yield_expanding_std (1497.1)
- **YAVATMAL**: area (19288.36), yield_expanding_mean (7098.8), yield_lag1 (3831.91), yield_per_area_lag1 (2211.71), yield_expanding_std (1459.7)

## SHAP Caveats

- Correlated predictors (for example `yield_lag1`, `yield_expanding_mean`, `yield_per_area_lag1`) share attribution mass; feature-level rankings can swap without changing model behavior.
- Label-encoded categoricals are suitable for tree SHAP, but encoded values should not be interpreted as ordinal effects.
- SHAP explains model behavior, not causal agronomy. Use explanations as diagnostics, not policy conclusions.

# Model Interpretability Report

## Global Feature Importance (Mean |SHAP|)

| Rank | Feature | Mean |SHAP| | Direction (mean SHAP) |
|------|---------|-------------|----------------------|
| 1 | area | 32496.0 | +3275.1 |
| 2 | yield_expanding_mean | 6802.9 | -772.4 |
| 3 | yield_per_area_lag1 | 3523.0 | +1115.3 |
| 4 | yield_lag1 | 2409.1 | -750.6 |
| 5 | yield_expanding_std | 2037.2 | +629.0 |
| 6 | crop_encoded | 1275.2 | -156.2 |
| 7 | yield_cv | 1138.0 | +1136.2 |
| 8 | year_normalized | 1059.5 | -636.8 |
| 9 | yield_yoy_change | 843.1 | -131.0 |
| 10 | precipitation | 814.9 | +149.9 |
| 11 | yield_lag2 | 764.7 | +18.8 |
| 12 | temperature_anomaly | 628.1 | -43.4 |
| 13 | district_encoded | 608.3 | +88.4 |
| 14 | temperature | 587.8 | -131.0 |
| 15 | precipitation_anomaly | 515.1 | +197.5 |

## Downside Risk Drivers

Features most associated with low-yield outcomes (negative SHAP = pushes yield down):

| Feature | Mean SHAP (high-risk samples) |
|---------|------------------------------|
| year_normalized | -2978.2 |
| crop_encoded | -787.4 |
| temperature | -286.1 |
| temperature_zscore | -201.1 |
| humidity_zscore | -73.9 |
| temperature_anomaly | -50.9 |
| humidity_anomaly | -31.6 |
| yield_lag2 | -24.6 |
| soil_type_encoded | -18.3 |
| yield_lag2_missing | -4.4 |

## Feature Importance by District

- **AHMEDNAGAR**: area (75515.53), yield_expanding_mean (16232.35), yield_expanding_std (9790.94), year_normalized (6713.89), yield_cv (4645.86)
- **AKOLA**: area (28556.7), yield_expanding_mean (5334.86), yield_per_area_lag1 (3564.35), yield_lag1 (2289.01), yield_cv (1221.09)
- **AMRAVATI**: area (23407.43), yield_per_area_lag1 (5367.89), yield_expanding_mean (4690.49), yield_lag1 (3103.32), yield_cv (1268.68)
- **AURANGABAD**: area (17924.48), yield_expanding_mean (5780.43), yield_per_area_lag1 (4331.45), yield_lag1 (2754.77), crop_encoded (2041.35)
- **BEED**: area (53458.14), yield_expanding_mean (8605.03), yield_lag1 (2320.89), crop_encoded (1994.07), yield_per_area_lag1 (1848.19)
- **BHANDARA**: area (25450.02), yield_expanding_mean (7522.72), yield_lag1 (1778.11), yield_per_area_lag1 (1271.9), yield_expanding_std (895.37)
- **BULDHANA**: area (28178.34), yield_expanding_mean (6138.27), yield_per_area_lag1 (2713.28), yield_lag1 (2105.12), crop_encoded (1221.07)
- **CHANDRAPUR**: area (23219.81), yield_expanding_mean (6248.42), yield_lag1 (2658.51), yield_per_area_lag1 (1572.28), yield_expanding_std (1035.17)
- **DHULE**: area (26974.35), yield_expanding_mean (6246.15), yield_per_area_lag1 (4861.45), yield_lag1 (3200.87), temperature (2288.9)
- **GADCHIROLI**: area (35887.07), yield_expanding_mean (9104.41), yield_lag1 (2274.99), yield_per_area_lag1 (1068.66), yield_expanding_std (628.55)
- **GONDIA**: area (34688.81), yield_expanding_mean (8260.17), yield_lag1 (2303.5), yield_per_area_lag1 (1190.69), yield_expanding_std (789.54)
- **HINGOLI**: area (23883.66), yield_expanding_mean (4010.47), yield_per_area_lag1 (3915.96), yield_lag1 (2325.8), crop_encoded (1516.79)
- **JALGAON**: area (17921.49), yield_per_area_lag1 (5958.43), yield_expanding_mean (1771.24), yield_lag1 (1572.36), crop_encoded (1422.18)
- **JALNA**: area (30204.62), yield_expanding_mean (3828.39), yield_per_area_lag1 (2823.15), yield_lag1 (1953.63), yield_expanding_std (1723.98)
- **KOLHAPUR**: area (24908.84), yield_expanding_mean (7347.71), yield_per_area_lag1 (6621.88), yield_lag1 (1697.84), yield_expanding_std (1166.77)
- **LATUR**: area (17095.46), yield_expanding_mean (6667.87), yield_per_area_lag1 (2438.93), yield_lag1 (2339.09), yield_expanding_std (1004.97)
- **NAGPUR**: area (39346.04), yield_expanding_mean (5473.47), yield_per_area_lag1 (4375.82), yield_lag1 (2947.69), crop_encoded (2154.05)
- **NANDED**: area (9372.02), yield_per_area_lag1 (3211.91), yield_expanding_mean (3177.69), yield_lag1 (2086.49), yield_expanding_std (1093.09)
- **NANDURBAR**: area (21432.06), yield_expanding_mean (5156.9), yield_per_area_lag1 (4900.92), yield_lag1 (1663.48), yield_expanding_std (1075.82)
- **NASHIK**: area (38892.49), yield_expanding_mean (11499.17), yield_expanding_std (5057.82), yield_per_area_lag1 (3950.07), yield_lag1 (3261.58)
- **OSMANABAD**: area (40089.61), yield_expanding_mean (9959.32), yield_expanding_std (3144.95), yield_per_area_lag1 (2827.09), yield_lag1 (1673.92)
- **PARBHANI**: area (44205.68), yield_expanding_mean (5995.63), yield_per_area_lag1 (2739.99), yield_lag1 (1826.91), crop_encoded (1215.38)
- **PUNE**: area (41242.24), yield_expanding_mean (8928.11), yield_per_area_lag1 (4986.71), yield_expanding_std (4950.52), year_normalized (3772.39)
- **SANGLI**: area (35953.11), yield_per_area_lag1 (4769.12), yield_expanding_mean (2816.48), yield_lag1 (2099.11), crop_encoded (1648.47)
- **SATARA**: area (23680.4), yield_per_area_lag1 (4872.57), yield_expanding_mean (3822.43), yield_lag1 (3150.87), district_encoded (1687.03)
- **SOLAPUR**: area (62742.13), yield_expanding_mean (10219.83), yield_expanding_std (4847.04), year_normalized (4482.9), yield_lag1 (2893.85)
- **WARDHA**: area (25023.3), yield_expanding_mean (6439.9), yield_per_area_lag1 (3230.47), yield_lag1 (2013.12), yield_expanding_std (824.85)
- **WASHIM**: area (24686.1), yield_expanding_mean (7600.5), yield_lag1 (3101.89), yield_per_area_lag1 (2295.55), yield_lag2 (1025.62)
- **YAVATMAL**: area (23590.8), yield_expanding_mean (6451.25), yield_lag1 (3018.62), yield_per_area_lag1 (2621.69), yield_lag2 (890.17)

# Model Evaluation Report

## Point Prediction Metrics (Median)

| Model | RMSE | MAE | WAPE (%) | MAPE (%) | Mean Pinball |
|-------|------|-----|----------|----------|--------------|
| Quantile Random Forest | 29,798 | 16,062 | 34.7 | 68.7 | 5089.0 |
| XGBoost Quantile | 26,824 | 14,975 | 32.4 | 65.1 | 5000.1 |
| Bayesian Ridge | 31,363 | 21,442 | 46.4 | 368.2 | 7037.3 |

## Uncertainty Calibration (80% Prediction Interval)

| Model | PICP (target: 0.80) | PINAW | Mean Width |
|-------|---------------------|-------|------------|
| Quantile Random Forest | 0.923 | 0.178 | 63,058 |
| XGBoost Quantile | 0.550 | 0.082 | 29,199 |
| Bayesian Ridge | 0.818 | 0.171 | 60,539 |

### Interpreting These Metrics
- **PICP close to 0.80**: The model's 80% intervals contain the true value ~80% of the time. If PICP >> 0.80, intervals are too wide (conservative). If PICP << 0.80, intervals are too narrow (overconfident).
- **PINAW as low as possible**: Given adequate coverage, narrower intervals are more useful for decision-making.

## Uncertainty by Season

| season   |   n_samples |   mean_yield |   mean_prediction |     mae |   coverage |   mean_interval_width |
|:---------|------------:|-------------:|------------------:|--------:|-----------:|----------------------:|
| Kharif   |          58 |      31526.7 |           38444   | 12501.7 |       0.95 |               49241.3 |
| Rabi     |         162 |      51504.9 |           55865.1 | 17336.7 |       0.91 |               68004.4 |

## Uncertainty by Crop

| crop   |   n_samples |   mean_yield |   mean_prediction |     mae |   coverage |   mean_interval_width |
|:-------|------------:|-------------:|------------------:|--------:|-----------:|----------------------:|
| Bajra  |          58 |      31526.7 |           38444   | 12501.7 |       0.95 |               49241.3 |
| Jowar  |          75 |      58098.7 |           64960   | 24462.7 |       0.88 |               76599.7 |
| Wheat  |          87 |      45820.7 |           48024.7 | 11193.7 |       0.94 |               60594.5 |

## Uncertainty by District (Test Set)

| district   |   n_samples |   mean_yield |   mean_prediction |      mae |   coverage |   mean_interval_width |
|:-----------|------------:|-------------:|------------------:|---------:|-----------:|----------------------:|
| AHMEDNAGAR |           9 |    142711    |         152756    | 70600    |       0.78 |             203503    |
| AKOLA      |           6 |     14233.3  |          17266.7  |  3033.33 |       1    |              29053.3  |
| AMRAVATI   |           5 |     44820    |          40140    |  4680    |       1    |              42716    |
| AURANGABAD |           9 |     39177.8  |          78677.8  | 40677.8  |       0.67 |             103386    |
| BEED       |           9 |     81422.2  |         102250    | 31638.9  |       0.78 |              98403.3  |
| BHANDARA   |           3 |     14066.7  |          12633.3  |  1433.33 |       1    |              16633.3  |
| BULDHANA   |           9 |     28333.3  |          28983.3  |  3416.67 |       1    |              34405.6  |
| CHANDRAPUR |           6 |     13416.7  |          13366.7  |  2666.67 |       1    |              18331.4  |
| DHULE      |           9 |     70188.9  |          63961.1  |  9594.44 |       1    |              65305.6  |
| GADCHIROLI |           6 |       900    |            858.33 |   258.33 |       1    |              11386.7  |
| GONDIA     |           3 |      1466.67 |           1766.67 |   300    |       1    |               7003.33 |
| HINGOLI    |           6 |     34100    |          43216.7  | 12283.3  |       0.67 |              45098.3  |
| JALGAON    |           9 |     41666.7  |          40016.7  |  6727.78 |       1    |              60270.5  |
| JALNA      |           9 |     18933.3  |          41761.1  | 23005.6  |       0.89 |              81147    |
| KOLHAPUR   |           6 |     26216.7  |          20083.3  |  8866.67 |       0.83 |              27210    |
| LATUR      |           9 |     19288.9  |          24827.8  |  8394.44 |       0.89 |              27079.3  |
| NAGPUR     |           6 |     53666.7  |          44608.3  |  9225    |       1    |              55893.3  |
| NANDED     |           6 |     28316.7  |          37500    |  9183.33 |       0.83 |              35980    |
| NANDURBAR  |           9 |     26188.9  |          24822.2  |  4988.89 |       1    |              36432.6  |
| NASHIK     |           9 |     76566.7  |          83577.8  | 15577.8  |       1    |              92309.2  |
| OSMANABAD  |           9 |     46488.9  |          67883.3  | 27438.9  |       0.89 |              69042.2  |
| PARBHANI   |           9 |     50588.9  |          54444.4  | 10477.8  |       1    |              57504.8  |
| PUNE       |           9 |     88233.3  |         104606    | 27127.8  |       1    |             137130    |
| SANGLI     |           9 |     58044.4  |          51127.8  | 21516.7  |       0.89 |              66462.2  |
| SATARA     |           9 |     59700    |          61755.6  | 11211.1  |       1    |              66678.9  |
| SOLAPUR    |           9 |    100922    |          88877.8  | 37955.6  |       0.78 |             111563    |
| WARDHA     |           6 |     15616.7  |          15225    |  1991.67 |       1    |              22205    |
| WASHIM     |           9 |     13397.2  |          11438.9  |  2452.78 |       1    |              14842.2  |
| YAVATMAL   |           8 |     15771.9  |          18418.8  |  5596.88 |       1    |              23509.2  |

## Error by Actual Yield Decile

|   yield_decile |   n_samples |   mean_yield |      mae |   coverage |   mean_interval_width |
|---------------:|------------:|-------------:|---------:|-----------:|----------------------:|
|              0 |          22 |       279.55 |   434.09 |       0.95 |               4251.27 |
|              1 |          22 |      1704.55 |  1109.09 |       1    |               8764.12 |
|              2 |          22 |      5640.91 |  7163.64 |       1    |              31025    |
|              3 |          22 |     15081.8  | 12934.1  |       0.91 |              42553.3  |
|              4 |          23 |     23752.2  | 13065.2  |       0.96 |              53836.7  |
|              5 |          21 |     32976.2  | 11088.1  |       0.86 |              51132.9  |
|              6 |          22 |     46713.6  | 21270.5  |       0.82 |              71974.3  |
|              7 |          22 |     64109.1  | 26854.5  |       0.82 |              82843.2  |
|              8 |          22 |     96804.6  | 22845.5  |       1    |             118811    |
|              9 |          22 |    175736    | 43765.9  |       0.91 |             165262    |

## Uncertainty by Data Regime

| history_regime   |   n_samples |     mae |   coverage |   mean_interval_width |
|:-----------------|------------:|--------:|-----------:|----------------------:|
| mid_history_5_8  |           2 |  1300   |       1    |                8520   |
| high_history_>=9 |         218 | 16197.5 |       0.92 |               63558.1 |

## Interval Reliability by Width Bin

| width_bin           |   n_samples |   mean_interval_width |   empirical_coverage |
|:--------------------|------------:|----------------------:|---------------------:|
| (699.999, 13512.88] |          44 |               4641.88 |                1     |
| (13512.88, 40450.0] |          44 |              25625.9  |                0.932 |
| (40450.0, 57236.0]  |          44 |              47677.1  |                0.955 |
| (57236.0, 99340.0]  |          44 |              77277.5  |                0.909 |
| (99340.0, 275700.0] |          44 |             160066    |                0.818 |

Interpretation: empirical coverage should be stable across width bins. If narrow-bin coverage is very low, the model is overconfident in seemingly easy cases.

# Model Evaluation Report

## Point Prediction Metrics (Median)

| Model | RMSE | MAE | MAPE (%) |
|-------|------|-----|----------|
| Quantile Random Forest | 30,243 | 16,149 | 72.2 |
| XGBoost Quantile | 27,750 | 15,301 | 64.9 |
| Bayesian Ridge | 28,761 | 18,788 | 359.8 |

## Uncertainty Calibration (80% Prediction Interval)

| Model | PICP (target: 0.80) | PINAW | Mean Width |
|-------|---------------------|-------|------------|
| Quantile Random Forest | 0.927 | 0.181 | 64,202 |
| XGBoost Quantile | 0.491 | 0.083 | 29,475 |
| Bayesian Ridge | 0.841 | 0.169 | 60,039 |

### Interpreting These Metrics
- **PICP close to 0.80**: The model's 80% intervals contain the true value ~80% of the time. If PICP >> 0.80, intervals are too wide (conservative). If PICP << 0.80, intervals are too narrow (overconfident).
- **PINAW as low as possible**: Given adequate coverage, narrower intervals are more useful for decision-making.

## Uncertainty by Season

| season   |   n_samples |   mean_yield |   mean_prediction |     mae |   coverage |   mean_interval_width |
|:---------|------------:|-------------:|------------------:|--------:|-----------:|----------------------:|
| Kharif   |          58 |      31526.7 |           39700   | 12414.7 |       0.95 |               48849.2 |
| Rabi     |         162 |      51504.9 |           56268.8 | 17485.5 |       0.92 |               69698.5 |

## Uncertainty by District (Test Set)

| district   |   n_samples |   mean_yield |   mean_prediction |      mae |   coverage |   mean_interval_width |
|:-----------|------------:|-------------:|------------------:|---------:|-----------:|----------------------:|
| AHMEDNAGAR |           9 |    142711    |         159567    | 71122.2  |       0.67 |             196805    |
| AKOLA      |           6 |     14233.3  |          17166.7  |  2933.33 |       1    |              32452.2  |
| AMRAVATI   |           5 |     44820    |          41410    |  3410    |       1    |              44616    |
| AURANGABAD |           9 |     39177.8  |          76322.2  | 38100    |       0.78 |             109570    |
| BEED       |           9 |     81422.2  |         104011    | 32822.2  |       0.78 |             102411    |
| BHANDARA   |           3 |     14066.7  |          13533.3  |  1600    |       1    |              15813.3  |
| BULDHANA   |           9 |     28333.3  |          28505.6  |  2972.22 |       1    |              35702.3  |
| CHANDRAPUR |           6 |     13416.7  |          12975    |  2841.67 |       1    |              18221.7  |
| DHULE      |           9 |     70188.9  |          63727.8  |  9038.89 |       1    |              66969.7  |
| GADCHIROLI |           6 |       900    |            833.33 |   266.67 |       1    |              10450    |
| GONDIA     |           3 |      1466.67 |           1766.67 |   366.67 |       1    |               5286.67 |
| HINGOLI    |           6 |     34100    |          42375    | 11875    |       0.83 |              45793.4  |
| JALGAON    |           9 |     41666.7  |          39755.6  |  7011.11 |       1    |              60807    |
| JALNA      |           9 |     18933.3  |          46322.2  | 27522.2  |       0.89 |              78104    |
| KOLHAPUR   |           6 |     26216.7  |          20025    |  7625    |       0.83 |              26795.8  |
| LATUR      |           9 |     19288.9  |          25155.6  |  8722.22 |       0.78 |              26666.7  |
| NAGPUR     |           6 |     53666.7  |          44925    |  8875    |       1    |              53403.3  |
| NANDED     |           6 |     28316.7  |          37983.3  |  9666.67 |       1    |              42028.3  |
| NANDURBAR  |           9 |     26188.9  |          25922.2  |  4033.33 |       1    |              36744.9  |
| NASHIK     |           9 |     76566.7  |          87755.6  | 17200    |       1    |              97094    |
| OSMANABAD  |           9 |     46488.9  |          68711.1  | 28366.7  |       0.78 |              68520    |
| PARBHANI   |           9 |     50588.9  |          52000    | 10244.4  |       1    |              60948.6  |
| PUNE       |           9 |     88233.3  |         104322    | 29655.6  |       1    |             148052    |
| SANGLI     |           9 |     58044.4  |          51238.9  | 19172.2  |       1    |              73542.3  |
| SATARA     |           9 |     59700    |          62227.8  | 11005.6  |       1    |              67002.2  |
| SOLAPUR    |           9 |    100922    |          89972.2  | 37194.4  |       0.78 |             108029    |
| WARDHA     |           6 |     15616.7  |          14466.7  |  2516.67 |       1    |              20488    |
| WASHIM     |           9 |     13397.2  |          11400    |  2558.33 |       1    |              14409.4  |
| YAVATMAL   |           8 |     15771.9  |          18556.2  |  4934.38 |       1    |              22229.2  |

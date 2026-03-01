# Stress Test Report

These scenarios simulate partial upstream data failure to quantify robustness.

| scenario                 |    rmse |     mae |   picp_80 |   pinaw_80 |
|:-------------------------|--------:|--------:|----------:|-----------:|
| baseline                 | 29797.5 | 16062   |  0.922727 |   0.177928 |
| weather_features_missing | 29861.2 | 16495.3 |  0.9      |   0.176667 |
| lag_features_missing     | 29747.9 | 17537.1 |  0.931818 |   0.194228 |

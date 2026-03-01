# Crop Yield Forecast — Decision Support Report

**Model**: Quantile Random Forest
**Generated for**: 220 district-crop-season-year combinations

---

## How to Read This Report

Each row provides:
- **Forecast Median**: Best single-point estimate of yield
- **Lower (10th pct)**: Downside scenario — yield is unlikely to fall below this
- **Upper (90th pct)**: Upside scenario — yield is unlikely to exceed this
- **Confidence**: HIGH / MEDIUM / LOW based on data quality and model reliability
- **Notes**: Specific flags about data quality or model limitations

**This is NOT a guarantee.** These forecasts reflect historical patterns. Events not captured in the training data (new pests, policy changes, extreme climate events beyond historical range) will cause deviations.

---

## Confidence Summary

- **HIGH**: 219 forecasts (100%)
- **MEDIUM**: 1 forecasts (0%)
- **LOW**: 0 forecasts (0%)

---

## Forecast Table

| district   | crop   | season   |   year |   actual_yield |   forecast_lower_10pct |   forecast_median |   forecast_upper_90pct | confidence   |
|:-----------|:-------|:---------|-------:|---------------:|-----------------------:|------------------:|-----------------------:|:-------------|
| AHMEDNAGAR | Bajra  | Kharif   |   2012 |          55400 |                  86230 |            148900 |                 216300 | HIGH         |
| AHMEDNAGAR | Bajra  | Kharif   |   2013 |         188200 |                  59570 |            142700 |                 191000 | MEDIUM       |
| AHMEDNAGAR | Bajra  | Kharif   |   2014 |         107700 |                  80580 |            148900 |                 224800 | HIGH         |
| AHMEDNAGAR | Jowar  | Rabi     |   2012 |          67000 |                  92030 |            225400 |                 330800 | HIGH         |
| AHMEDNAGAR | Jowar  | Rabi     |   2013 |         354500 |                  92400 |            207700 |                 342200 | HIGH         |
| AHMEDNAGAR | Jowar  | Rabi     |   2014 |         279800 |                 117900 |            227900 |                 350600 | HIGH         |
| AHMEDNAGAR | Wheat  | Rabi     |   2012 |          46100 |                   2827 |            100800 |                 236000 | HIGH         |
| AHMEDNAGAR | Wheat  | Rabi     |   2013 |         100700 |                  46710 |            117300 |                 248900 | HIGH         |
| AHMEDNAGAR | Wheat  | Rabi     |   2014 |          85000 |                  39210 |            116500 |                 248100 | HIGH         |
| AKOLA      | Bajra  | Kharif   |   2012 |            300 |                    100 |               300 |                    700 | HIGH         |
| AKOLA      | Bajra  | Kharif   |   2013 |            100 |                    100 |               300 |                   1000 | HIGH         |
| AKOLA      | Bajra  | Kharif   |   2014 |            100 |                    100 |               300 |                   1500 | HIGH         |
| AKOLA      | Wheat  | Rabi     |   2012 |          33900 |                   4330 |             39300 |                  76840 | HIGH         |
| AKOLA      | Wheat  | Rabi     |   2013 |          25200 |                   1937 |             34800 |                  63120 | HIGH         |
| AKOLA      | Wheat  | Rabi     |   2014 |          25800 |                   3280 |             28000 |                  61400 | HIGH         |
| AMRAVATI   | Bajra  | Kharif   |   2012 |            200 |                    100 |               200 |                    700 | HIGH         |
| AMRAVATI   | Jowar  | Rabi     |   2014 |            200 |                    100 |               200 |                   1010 | HIGH         |
| AMRAVATI   | Wheat  | Rabi     |   2012 |          71500 |                  36600 |             62450 |                  97300 | HIGH         |
| AMRAVATI   | Wheat  | Rabi     |   2013 |          65000 |                  31600 |             64800 |                  99130 | HIGH         |
| AMRAVATI   | Wheat  | Rabi     |   2014 |          87200 |                  38300 |             79400 |                 131640 | HIGH         |
| AURANGABAD | Bajra  | Kharif   |   2012 |          44500 |                  36760 |             92100 |                 129300 | HIGH         |
| AURANGABAD | Bajra  | Kharif   |   2013 |          38000 |                   1490 |             40700 |                 121800 | HIGH         |
| AURANGABAD | Bajra  | Kharif   |   2014 |          24200 |                   2679 |             66100 |                 123300 | HIGH         |
| AURANGABAD | Jowar  | Rabi     |   2012 |          26000 |                  60100 |            111800 |                 178800 | HIGH         |
| AURANGABAD | Jowar  | Rabi     |   2013 |          65400 |                  40050 |            112300 |                 184300 | HIGH         |
| AURANGABAD | Jowar  | Rabi     |   2014 |          44900 |                  52140 |            108400 |                 172530 | HIGH         |
| AURANGABAD | Wheat  | Rabi     |   2012 |          21500 |                   1525 |             41400 |                 105520 | HIGH         |
| AURANGABAD | Wheat  | Rabi     |   2013 |          54200 |                  21610 |             49900 |                 102640 | HIGH         |
| AURANGABAD | Wheat  | Rabi     |   2014 |          33900 |                  28610 |             64200 |                 112900 | HIGH         |
| BEED       | Bajra  | Kharif   |   2012 |          69000 |                  49200 |            108900 |                 143900 | HIGH         |
| BEED       | Bajra  | Kharif   |   2013 |         130300 |                  67600 |            108900 |                 146600 | HIGH         |
| BEED       | Bajra  | Kharif   |   2014 |          56200 |                  57700 |            114150 |                 160400 | HIGH         |
| BEED       | Jowar  | Rabi     |   2012 |          48200 |                  68190 |            129950 |                 201450 | HIGH         |
| BEED       | Jowar  | Rabi     |   2013 |         170200 |                  65200 |            145550 |                 236000 | HIGH         |
| BEED       | Jowar  | Rabi     |   2014 |         134800 |                  74280 |            143650 |                 216000 | HIGH         |
| BEED       | Wheat  | Rabi     |   2012 |          27000 |                  18300 |             42400 |                  65550 | HIGH         |
| BEED       | Wheat  | Rabi     |   2013 |          57100 |                  30060 |             70900 |                 102900 | HIGH         |
| BEED       | Wheat  | Rabi     |   2014 |          40000 |                  33550 |             71700 |                 112980 | HIGH         |
| BHANDARA   | Wheat  | Rabi     |   2012 |          14700 |                   6600 |             12700 |                  22400 | HIGH         |
| BHANDARA   | Wheat  | Rabi     |   2013 |          13600 |                   7600 |             15200 |                  22440 | HIGH         |
| BHANDARA   | Wheat  | Rabi     |   2014 |          13900 |                   5600 |             12700 |                  22400 | HIGH         |
| BULDHANA   | Bajra  | Kharif   |   2012 |           2100 |                    291 |              1100 |                   2600 | HIGH         |
| BULDHANA   | Bajra  | Kharif   |   2013 |           2300 |                    400 |              2000 |                  15200 | HIGH         |
| BULDHANA   | Bajra  | Kharif   |   2014 |            300 |                    200 |              1000 |                   3400 | HIGH         |
| BULDHANA   | Jowar  | Rabi     |   2012 |           7700 |                    358 |             11500 |                  22440 | HIGH         |
| BULDHANA   | Jowar  | Rabi     |   2013 |          10700 |                   2990 |             12350 |                  22100 | HIGH         |
| BULDHANA   | Jowar  | Rabi     |   2014 |           8900 |                   1900 |             10300 |                  21300 | HIGH         |
| BULDHANA   | Wheat  | Rabi     |   2012 |          53600 |                  34810 |             60200 |                  93900 | HIGH         |
| BULDHANA   | Wheat  | Rabi     |   2013 |          73900 |                  39570 |             72200 |                 111940 | HIGH         |
| BULDHANA   | Wheat  | Rabi     |   2014 |          95500 |                  36600 |             85900 |                 145560 | HIGH         |
| CHANDRAPUR | Jowar  | Rabi     |   2012 |           2500 |                    800 |              2150 |                   5610 | HIGH         |
| CHANDRAPUR | Jowar  | Rabi     |   2013 |           2300 |                   1200 |              2200 |                   5600 | HIGH         |
| CHANDRAPUR | Jowar  | Rabi     |   2014 |           2600 |                   1170 |              2400 |                   5420 | HIGH         |
| CHANDRAPUR | Wheat  | Rabi     |   2012 |          26700 |                  11490 |             24000 |                  43300 | HIGH         |
| CHANDRAPUR | Wheat  | Rabi     |   2013 |          28600 |                   7600 |             22100 |                  41000 | HIGH         |
| CHANDRAPUR | Wheat  | Rabi     |   2014 |          17800 |                  12450 |             25000 |                  43110 | HIGH         |
| DHULE      | Bajra  | Kharif   |   2012 |         116100 |                  67200 |            115400 |                 171300 | HIGH         |
| DHULE      | Bajra  | Kharif   |   2013 |         132900 |                  49200 |            105200 |                 154830 | HIGH         |
| DHULE      | Bajra  | Kharif   |   2014 |          97500 |                  62530 |            109100 |                 144040 | HIGH         |
| DHULE      | Jowar  | Rabi     |   2012 |          18100 |                   4200 |             15200 |                  34730 | HIGH         |
| DHULE      | Jowar  | Rabi     |   2013 |          26700 |                   5180 |             19300 |                  43510 | HIGH         |
| DHULE      | Jowar  | Rabi     |   2014 |          14800 |                    482 |             14600 |                  35330 | HIGH         |
| DHULE      | Wheat  | Rabi     |   2012 |          82400 |                  27800 |             63100 |                  93960 | HIGH         |
| DHULE      | Wheat  | Rabi     |   2013 |          77500 |                  34180 |             69000 |                 105400 | HIGH         |
| DHULE      | Wheat  | Rabi     |   2014 |          65700 |                  32230 |             62650 |                 102630 | HIGH         |
| GADCHIROLI | Jowar  | Rabi     |   2012 |           1500 |                    200 |              1200 |                   2600 | HIGH         |
| GADCHIROLI | Jowar  | Rabi     |   2013 |           1100 |                    100 |               900 |                  15200 | HIGH         |
| GADCHIROLI | Jowar  | Rabi     |   2014 |            300 |                    100 |               800 |                   2100 | HIGH         |
| GADCHIROLI | Wheat  | Rabi     |   2012 |            600 |                    100 |               700 |                  13200 | HIGH         |
| GADCHIROLI | Wheat  | Rabi     |   2013 |            700 |                    100 |               600 |                  15200 | HIGH         |
| GADCHIROLI | Wheat  | Rabi     |   2014 |           1200 |                    200 |               800 |                  15200 | HIGH         |
| GONDIA     | Wheat  | Rabi     |   2012 |           1800 |                    290 |              1700 |                   7100 | HIGH         |
| GONDIA     | Wheat  | Rabi     |   2013 |           1100 |                    200 |              1700 |                   4520 | HIGH         |
| GONDIA     | Wheat  | Rabi     |   2014 |           1500 |                    490 |              1900 |                   5220 | HIGH         |
| HINGOLI    | Jowar  | Rabi     |   2012 |          28900 |                   6600 |             19400 |                  28710 | HIGH         |
| HINGOLI    | Jowar  | Rabi     |   2013 |          11200 |                    900 |             18600 |                  35020 | HIGH         |
| HINGOLI    | Jowar  | Rabi     |   2014 |           5000 |                   1000 |             15050 |                  31060 | HIGH         |
| HINGOLI    | Wheat  | Rabi     |   2012 |          52300 |                  32770 |             60200 |                  78600 | HIGH         |
| HINGOLI    | Wheat  | Rabi     |   2013 |          74200 |                  38360 |             72900 |                 115900 | HIGH         |
| HINGOLI    | Wheat  | Rabi     |   2014 |          33000 |                  32200 |             68100 |                  97300 | HIGH         |
| JALGAON    | Bajra  | Kharif   |   2012 |          18200 |                   1690 |             24600 |                  56470 | HIGH         |
| JALGAON    | Bajra  | Kharif   |   2013 |          20800 |                   1737 |             20800 |                  44300 | HIGH         |
| JALGAON    | Bajra  | Kharif   |   2014 |          23200 |                   6010 |             24150 |                  54010 | HIGH         |
| JALGAON    | Jowar  | Rabi     |   2012 |          28300 |                  16380 |             39400 |                  70380 | HIGH         |
| JALGAON    | Jowar  | Rabi     |   2013 |          40300 |                  16020 |             34900 |                  64670 | HIGH         |
| JALGAON    | Jowar  | Rabi     |   2014 |          45300 |                  29180 |             49800 |                  67940 | HIGH         |
| JALGAON    | Wheat  | Rabi     |   2012 |          53000 |                   2840 |             46550 |                 115900 | HIGH         |
| JALGAON    | Wheat  | Rabi     |   2013 |          64800 |                  13300 |             43400 |                  77740 | HIGH         |
| JALGAON    | Wheat  | Rabi     |   2014 |          81100 |                  41360 |             74200 |                 124370 | HIGH         |
| JALNA      | Bajra  | Kharif   |   2012 |          14200 |                   3080 |             27200 |                  55950 | HIGH         |
| JALNA      | Bajra  | Kharif   |   2013 |          20100 |                   2376 |             19500 |                  49080 | HIGH         |
| JALNA      | Bajra  | Kharif   |   2014 |           7700 |                   6370 |             27050 |                  51680 | HIGH         |
| JALNA      | Jowar  | Rabi     |   2012 |          15000 |                  56070 |            112200 |                 179710 | HIGH         |
| JALNA      | Jowar  | Rabi     |   2013 |          88800 |                  46260 |            117700 |                 188100 | HIGH         |
| JALNA      | Jowar  | Rabi     |   2014 |           6500 |                   1741 |             54200 |                 144500 | HIGH         |
| JALNA      | Wheat  | Rabi     |   2012 |           2900 |                    584 |             24000 |                  51680 | HIGH         |
| JALNA      | Wheat  | Rabi     |   2013 |          13700 |                   1185 |             19550 |                  50200 | HIGH         |
| JALNA      | Wheat  | Rabi     |   2014 |           1500 |                    499 |             15500 |                  50200 | HIGH         |
| KOLHAPUR   | Jowar  | Rabi     |   2012 |          22200 |                   9700 |             19400 |                  27800 | HIGH         |
| KOLHAPUR   | Jowar  | Rabi     |   2013 |          31200 |                  11020 |             20850 |                  31740 | HIGH         |
| KOLHAPUR   | Jowar  | Rabi     |   2014 |          27100 |                   6580 |             21100 |                  36680 | HIGH         |
| KOLHAPUR   | Wheat  | Rabi     |   2012 |          20000 |                   8180 |             19300 |                  28730 | HIGH         |
| KOLHAPUR   | Wheat  | Rabi     |   2013 |          41700 |                   9680 |             20100 |                  33590 | HIGH         |
| KOLHAPUR   | Wheat  | Rabi     |   2014 |          15100 |                    705 |             19400 |                  48100 | HIGH         |
| LATUR      | Bajra  | Kharif   |   2012 |           2700 |                    700 |              2100 |                   3400 | HIGH         |
| LATUR      | Bajra  | Kharif   |   2013 |           1300 |                    300 |              1900 |                   4050 | HIGH         |
| LATUR      | Bajra  | Kharif   |   2014 |            400 |                    200 |              1600 |                   3600 | HIGH         |
| LATUR      | Jowar  | Rabi     |   2012 |          28200 |                  16200 |             25650 |                  41250 | HIGH         |
| LATUR      | Jowar  | Rabi     |   2013 |          29900 |                  15300 |             26500 |                  43380 | HIGH         |
| LATUR      | Jowar  | Rabi     |   2014 |           8100 |                   9680 |             22850 |                  43110 | HIGH         |
| LATUR      | Wheat  | Rabi     |   2012 |          47300 |                  18300 |             41000 |                  61500 | HIGH         |
| LATUR      | Wheat  | Rabi     |   2013 |          44900 |                  27920 |             48700 |                  69190 | HIGH         |
| LATUR      | Wheat  | Rabi     |   2014 |          10800 |                  27180 |             56100 |                  86300 | HIGH         |
| NAGPUR     | Jowar  | Rabi     |   2012 |           1600 |                    200 |              1500 |                   3010 | HIGH         |
| NAGPUR     | Jowar  | Rabi     |   2013 |           1500 |                    100 |               950 |                   3820 | HIGH         |
| NAGPUR     | Jowar  | Rabi     |   2014 |            400 |                    100 |               800 |                   3130 | HIGH         |
| NAGPUR     | Wheat  | Rabi     |   2012 |         124800 |                  41320 |            101900 |                 158400 | HIGH         |
| NAGPUR     | Wheat  | Rabi     |   2013 |          83100 |                  34900 |             81950 |                 136090 | HIGH         |
| NAGPUR     | Wheat  | Rabi     |   2014 |         110600 |                  34360 |             82450 |                 126950 | HIGH         |
| NANDED     | Jowar  | Rabi     |   2012 |          19300 |                   7510 |             24150 |                  37510 | HIGH         |
| NANDED     | Jowar  | Rabi     |   2013 |          21100 |                  13220 |             26500 |                  43300 | HIGH         |
| NANDED     | Jowar  | Rabi     |   2014 |          13000 |                   7540 |             22650 |                  32410 | HIGH         |
| NANDED     | Wheat  | Rabi     |   2012 |          43500 |                  13300 |             47700 |                  73030 | HIGH         |
| NANDED     | Wheat  | Rabi     |   2013 |          43800 |                  28520 |             55300 |                  82400 | HIGH         |
| NANDED     | Wheat  | Rabi     |   2014 |          29200 |                  29090 |             51600 |                  82700 | HIGH         |
| NANDURBAR  | Bajra  | Kharif   |   2012 |          16000 |                   5200 |             16900 |                  24100 | HIGH         |
| NANDURBAR  | Bajra  | Kharif   |   2013 |           5400 |                    211 |              9550 |                  22800 | HIGH         |
| NANDURBAR  | Bajra  | Kharif   |   2014 |           3200 |                    211 |              8300 |                  24100 | HIGH         |
| NANDURBAR  | Jowar  | Rabi     |   2012 |          28300 |                  16740 |             30400 |                  49070 | HIGH         |
| NANDURBAR  | Jowar  | Rabi     |   2013 |          29000 |                   7960 |             27300 |                  44290 | HIGH         |
| NANDURBAR  | Jowar  | Rabi     |   2014 |          18000 |                   1014 |             22100 |                  46000 | HIGH         |
| NANDURBAR  | Wheat  | Rabi     |   2012 |          50900 |                  18300 |             43250 |                  67900 | HIGH         |
| NANDURBAR  | Wheat  | Rabi     |   2013 |          45800 |                  11020 |             35800 |                  64720 | HIGH         |
| NANDURBAR  | Wheat  | Rabi     |   2014 |          39100 |                  16920 |             39700 |                  65300 | HIGH         |
| NASHIK     | Bajra  | Kharif   |   2012 |         124800 |                  81990 |            179900 |                 244500 | HIGH         |
| NASHIK     | Bajra  | Kharif   |   2013 |         167500 |                  81240 |            170100 |                 244500 | HIGH         |
| NASHIK     | Bajra  | Kharif   |   2014 |         108900 |                  78990 |            170100 |                 244500 | HIGH         |
| NASHIK     | Jowar  | Rabi     |   2012 |           2400 |                    142 |              4150 |                  15310 | HIGH         |
| NASHIK     | Jowar  | Rabi     |   2013 |           5500 |                    352 |              5200 |                  16920 | HIGH         |
| NASHIK     | Jowar  | Rabi     |   2014 |           3700 |                    169 |              4400 |                  14140 | HIGH         |
| NASHIK     | Wheat  | Rabi     |   2012 |          53200 |                   1941 |             59600 |                 137970 | HIGH         |
| NASHIK     | Wheat  | Rabi     |   2013 |         111900 |                  39300 |             86900 |                 144500 | HIGH         |
| NASHIK     | Wheat  | Rabi     |   2014 |         111200 |                  62770 |            109450 |                 158400 | HIGH         |
| OSMANABAD  | Bajra  | Kharif   |   2012 |           5200 |                   3900 |              7700 |                  12800 | HIGH         |
| OSMANABAD  | Bajra  | Kharif   |   2013 |          12000 |                   4290 |              8000 |                  15000 | HIGH         |
| OSMANABAD  | Bajra  | Kharif   |   2014 |           4400 |                   3280 |              9500 |                  22800 | HIGH         |
| OSMANABAD  | Jowar  | Rabi     |   2012 |          95300 |                  86160 |            173050 |                 236000 | HIGH         |
| OSMANABAD  | Jowar  | Rabi     |   2013 |         167400 |                  88700 |            157550 |                 236000 | HIGH         |
| OSMANABAD  | Jowar  | Rabi     |   2014 |          74500 |                  72960 |            165450 |                 235700 | HIGH         |
| OSMANABAD  | Wheat  | Rabi     |   2012 |          11300 |                  19350 |             34700 |                  59210 | HIGH         |
| OSMANABAD  | Wheat  | Rabi     |   2013 |          41200 |                  13300 |             27400 |                  49750 | HIGH         |
| OSMANABAD  | Wheat  | Rabi     |   2014 |           7100 |                  18840 |             35050 |                  60200 | HIGH         |
| PARBHANI   | Bajra  | Kharif   |   2012 |           4000 |                    102 |              3700 |                   7100 | HIGH         |
| PARBHANI   | Bajra  | Kharif   |   2013 |           2000 |                    196 |              2600 |                   5900 | HIGH         |
| PARBHANI   | Bajra  | Kharif   |   2014 |            400 |                    204 |              2200 |                   5910 | HIGH         |
| PARBHANI   | Jowar  | Rabi     |   2012 |         135300 |                  79040 |            133950 |                 186800 | HIGH         |
| PARBHANI   | Jowar  | Rabi     |   2013 |         162200 |                  67200 |            124100 |                 178860 | HIGH         |
| PARBHANI   | Jowar  | Rabi     |   2014 |          87900 |                   2840 |            102950 |                 161630 | HIGH         |
| PARBHANI   | Wheat  | Rabi     |   2012 |          21400 |                   1020 |             32600 |                  64850 | HIGH         |
| PARBHANI   | Wheat  | Rabi     |   2013 |          23300 |                  18230 |             34900 |                  64200 | HIGH         |
| PARBHANI   | Wheat  | Rabi     |   2014 |          18800 |                  13710 |             31000 |                  55830 | HIGH         |
| PUNE       | Bajra  | Kharif   |   2012 |          16700 |                   6400 |             40700 |                  79000 | HIGH         |
| PUNE       | Bajra  | Kharif   |   2013 |          41600 |                   9500 |             40850 |                  84070 | HIGH         |
| PUNE       | Bajra  | Kharif   |   2014 |          26300 |                   7690 |             36400 |                  82400 | HIGH         |
| PUNE       | Jowar  | Rabi     |   2012 |          87000 |                  70550 |            186900 |                 318000 | HIGH         |
| PUNE       | Jowar  | Rabi     |   2013 |         158800 |                  86800 |            180750 |                 330800 | HIGH         |
| PUNE       | Jowar  | Rabi     |   2014 |         131700 |                  63800 |            181600 |                 330800 | HIGH         |
| PUNE       | Wheat  | Rabi     |   2012 |          93800 |                   2840 |             85950 |                 131110 | HIGH         |
| PUNE       | Wheat  | Rabi     |   2013 |         129900 |                  50700 |            102600 |                 143900 | HIGH         |
| PUNE       | Wheat  | Rabi     |   2014 |         108300 |                   2155 |             83150 |                 132820 | HIGH         |
| SANGLI     | Bajra  | Kharif   |   2012 |           4800 |                   1469 |             15000 |                  48460 | HIGH         |
| SANGLI     | Bajra  | Kharif   |   2013 |           7200 |                   1600 |              9700 |                  36310 | HIGH         |
| SANGLI     | Bajra  | Kharif   |   2014 |          53100 |                   3700 |             33050 |                  88640 | HIGH         |
| SANGLI     | Jowar  | Rabi     |   2012 |          43900 |                  41900 |             86850 |                 160400 | HIGH         |
| SANGLI     | Jowar  | Rabi     |   2013 |         124500 |                  41900 |             87350 |                 160400 | HIGH         |
| SANGLI     | Jowar  | Rabi     |   2014 |         130000 |                  42710 |            100950 |                 148400 | HIGH         |
| SANGLI     | Wheat  | Rabi     |   2012 |          36500 |                   1700 |             36500 |                  60200 | HIGH         |
| SANGLI     | Wheat  | Rabi     |   2013 |          51500 |                  20270 |             41800 |                  65340 | HIGH         |
| SANGLI     | Wheat  | Rabi     |   2014 |          70900 |                  23920 |             49950 |                  72900 | HIGH         |
| SATARA     | Bajra  | Kharif   |   2012 |           7500 |                    900 |             12600 |                  45900 | HIGH         |
| SATARA     | Bajra  | Kharif   |   2013 |          15600 |                   3100 |             21500 |                  47770 | HIGH         |
| SATARA     | Bajra  | Kharif   |   2014 |          22100 |                   8300 |             37500 |                  83930 | HIGH         |
| SATARA     | Jowar  | Rabi     |   2012 |          70700 |                  57700 |            105200 |                 146600 | HIGH         |
| SATARA     | Jowar  | Rabi     |   2013 |         112200 |                  60100 |            105200 |                 145880 | HIGH         |
| SATARA     | Jowar  | Rabi     |   2014 |         127100 |                  45400 |            106700 |                 144500 | HIGH         |
| SATARA     | Wheat  | Rabi     |   2012 |          58500 |                  28000 |             57150 |                  86500 | HIGH         |
| SATARA     | Wheat  | Rabi     |   2013 |          62200 |                  28180 |             52800 |                  81420 | HIGH         |
| SATARA     | Wheat  | Rabi     |   2014 |          61400 |                  34100 |             61400 |                  86300 | HIGH         |
| SOLAPUR    | Bajra  | Kharif   |   2012 |            200 |                    400 |              3900 |                  10680 | HIGH         |
| SOLAPUR    | Bajra  | Kharif   |   2013 |           2200 |                    800 |              3600 |                   7730 | HIGH         |
| SOLAPUR    | Bajra  | Kharif   |   2014 |           2200 |                    340 |              2700 |                   9640 | HIGH         |
| SOLAPUR    | Jowar  | Rabi     |   2012 |         132900 |                 101100 |            211900 |                 343760 | HIGH         |
| SOLAPUR    | Jowar  | Rabi     |   2013 |         304500 |                 101100 |            216300 |                 380600 | HIGH         |
| SOLAPUR    | Jowar  | Rabi     |   2014 |         354100 |                 110640 |            230600 |                 353800 | HIGH         |
| SOLAPUR    | Wheat  | Rabi     |   2012 |          21800 |                  13300 |             42300 |                  79680 | HIGH         |
| SOLAPUR    | Wheat  | Rabi     |   2013 |          35800 |                  24050 |             48800 |                  82500 | HIGH         |
| SOLAPUR    | Wheat  | Rabi     |   2014 |          54600 |                  26800 |             49650 |                  82400 | HIGH         |
| WARDHA     | Jowar  | Rabi     |   2012 |            800 |                    100 |               300 |                   1230 | HIGH         |
| WARDHA     | Jowar  | Rabi     |   2013 |           2200 |                    100 |               600 |                   2200 | HIGH         |
| WARDHA     | Jowar  | Rabi     |   2014 |           1100 |                    100 |               800 |                   2940 | HIGH         |
| WARDHA     | Wheat  | Rabi     |   2012 |          36000 |                  16670 |             30100 |                  52030 | HIGH         |
| WARDHA     | Wheat  | Rabi     |   2013 |          33700 |                  13800 |             31000 |                  50200 | HIGH         |
| WARDHA     | Wheat  | Rabi     |   2014 |          19900 |                    902 |             24000 |                  46000 | HIGH         |
| WASHIM     | Bajra  | Kharif   |   2012 |            200 |                    100 |               200 |                    700 | HIGH         |
| WASHIM     | Bajra  | Kharif   |   2013 |            300 |                    100 |               200 |                    810 | HIGH         |
| WASHIM     | Bajra  | Kharif   |   2014 |            175 |                      5 |               200 |                    610 | HIGH         |
| WASHIM     | Jowar  | Rabi     |   2012 |            200 |                    100 |               200 |                    700 | HIGH         |
| WASHIM     | Jowar  | Rabi     |   2013 |            300 |                    100 |               200 |                   1500 | HIGH         |
| WASHIM     | Jowar  | Rabi     |   2014 |           1300 |                    100 |               300 |                   1500 | HIGH         |
| WASHIM     | Wheat  | Rabi     |   2012 |          27100 |                   8270 |             24400 |                  43300 | HIGH         |
| WASHIM     | Wheat  | Rabi     |   2013 |          50200 |                  16790 |             33600 |                  60230 | HIGH         |
| WASHIM     | Wheat  | Rabi     |   2014 |          40800 |                  24200 |             43300 |                  70100 | HIGH         |
| YAVATMAL   | Bajra  | Kharif   |   2012 |            300 |                    100 |               300 |                   2100 | HIGH         |
| YAVATMAL   | Bajra  | Kharif   |   2013 |            100 |                    100 |               300 |                   2600 | HIGH         |
| YAVATMAL   | Bajra  | Kharif   |   2014 |            175 |                     16 |               200 |                   1610 | HIGH         |
| YAVATMAL   | Jowar  | Rabi     |   2012 |            200 |                    100 |               300 |                   5020 | HIGH         |
| YAVATMAL   | Jowar  | Rabi     |   2014 |           3300 |                    100 |               800 |                   5500 | HIGH         |
| YAVATMAL   | Wheat  | Rabi     |   2012 |          64600 |                  27770 |             58500 |                  83800 | HIGH         |
| YAVATMAL   | Wheat  | Rabi     |   2013 |          30700 |                  22770 |             51600 |                  78690 | HIGH         |
| YAVATMAL   | Wheat  | Rabi     |   2014 |          26800 |                  13260 |             36450 |                  62730 | HIGH         |

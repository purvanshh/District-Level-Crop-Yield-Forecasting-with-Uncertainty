# Data Quality Report

## Dataset Overview
- **Rows**: 1345
- **Districts**: 30
- **Crops**: 3
- **Year range**: 1997–2014
- **Districts**: AHMEDNAGAR, AKOLA, AMRAVATI, AURANGABAD, BEED, BHANDARA, BULDHANA, CHANDRAPUR, DHULE, GADCHIROLI, GONDIA, HINGOLI, JALGAON, JALNA, KOLHAPUR, LATUR, NAGPUR, NANDED, NANDURBAR, NASHIK, OSMANABAD, PARBHANI, PUNE, SANGLI, SATARA, SOLAPUR, THANE, WARDHA, WASHIM, YAVATMAL
- **Crops**: Bajra, Jowar, Wheat
- **Seasons**: Kharif, Rabi

## Source & Limitations
- **Source**: Government of Maharashtra crop statistics, combined with weather data
  (likely from India Meteorological Department or API-sourced averages).
- **Temporal resolution**: Annual (one record per district-crop-season-year).
  Sub-annual weather aggregates (30/60/90-day) are NOT available in this dataset.
- **Spatial resolution**: District-level. No sub-district or plot-level data.
- **Weather data**: Single annual average for temperature, precipitation, humidity.
  These are coarse proxies for the actual growing-season weather that drives yield.
- **Soil type**: Categorical, assigned per record. No soil chemistry or moisture data.

## Missingness
- No missing values detected in core columns.

## Schema & Key Integrity
- Duplicate panel keys `(district, crop, season, year)`: 0
- Schema signature:
  - `district`: `str`
  - `crop`: `str`
  - `season`: `str`
  - `soil_type`: `str`
  - `year`: `int64`
  - `area`: `int64`
  - `yield`: `int64`
  - `temperature`: `float64`
  - `precipitation`: `float64`
  - `humidity`: `float64`
  - `yield_per_area`: `float64`

## Impossible Values Checks
- `negative_yield`: 0
- `nonpositive_area`: 0
- `humidity_out_of_bounds`: 0
- `temperature_out_of_bounds`: 0
- `precipitation_negative`: 0

## Year Gaps (Missing Years per District-Crop)
- **AHMEDNAGAR** / Jowar: missing years [2005]
- **AKOLA** / Jowar: missing years [1999, 2005, 2012, 2013, 2014]
- **AMRAVATI** / Bajra: missing years [2013, 2014]
- **AMRAVATI** / Jowar: missing years [2004, 2005, 2006, 2007, 2008, 2009, 2012, 2013]
- **AMRAVATI** / Wheat: missing years [2007]
- **AURANGABAD** / Jowar: missing years [2005]
- **BEED** / Jowar: missing years [2005]
- **BHANDARA** / Jowar: missing years [2005, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014]
- **BHANDARA** / Wheat: missing years [2007]
- **BULDHANA** / Jowar: missing years [2005]
- **CHANDRAPUR** / Jowar: missing years [2003, 2005]
- **CHANDRAPUR** / Wheat: missing years [2007]
- **DHULE** / Jowar: missing years [2005]
- **GADCHIROLI** / Jowar: missing years [2005]
- **GADCHIROLI** / Wheat: missing years [2007]
- **GONDIA** / Bajra: missing years [1997, 1998, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014]
- **GONDIA** / Jowar: missing years [1997, 1998, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014]
- **GONDIA** / Wheat: missing years [1997, 1998, 2007]
- **HINGOLI** / Bajra: missing years [1997, 1998, 1999, 2012, 2013, 2014]
- **HINGOLI** / Jowar: missing years [1997, 1998, 1999, 2005]
- ... and 30 more groups with gaps.

## Suspicious Yields (|z-score| > 3)
- **AKOLA** / Jowar / 1997: yield=900 (median=100, z=3.42)
- **AMRAVATI** / Jowar / 2010: yield=1,100 (median=100, z=3.12)
- **GONDIA** / Wheat / 1999: yield=58,400 (median=1,900, z=3.88)
- **KOLHAPUR** / Wheat / 2013: yield=41,700 (median=17,700, z=3.02)
- **NAGPUR** / Jowar / 1998: yield=11,500 (median=2,200, z=3.21)
- **SATARA** / Wheat / 2007: yield=940 (median=64,000, z=-3.31)
- **WARDHA** / Jowar / 2013: yield=2,200 (median=500, z=3.25)
- **YAVATMAL** / Jowar / 2003: yield=12,800 (median=100, z=3.0)

## Area Magnitude Shifts
- **AHMEDNAGAR** / Jowar / 2007: area=5,034 (median=503,900)
- **AKOLA** / Jowar / 1997: area=3,400 (median=100)
- **BEED** / Bajra / 2007: area=1,621 (median=163,800)
- **BEED** / Jowar / 2007: area=2,426 (median=250,000)
- **DHULE** / Bajra / 2007: area=1,045 (median=127,350)
- **GONDIA** / Wheat / 1999: area=45,100 (median=2,700)
- **LATUR** / Jowar / 2007: area=292 (median=28,900)
- **LATUR** / Wheat / 2007: area=380 (median=27,900)
- **NANDED** / Jowar / 2007: area=271 (median=29,200)
- **NANDURBAR** / Jowar / 2007: area=283 (median=25,150)
- **OSMANABAD** / Bajra / 2007: area=206 (median=17,700)
- **OSMANABAD** / Jowar / 2007: area=2,521 (median=245,300)
- **PARBHANI** / Jowar / 2007: area=1,606 (median=171,300)
- **PUNE** / Wheat / 2007: area=734 (median=59,800)
- **SANGLI** / Jowar / 2007: area=1,386 (median=155,000)
- **SATARA** / Jowar / 2007: area=975 (median=141,300)
- **SATARA** / Wheat / 2007: area=433 (median=36,200)
- **SOLAPUR** / Jowar / 2007: area=6,178 (median=641,200)
- **YAVATMAL** / Jowar / 2003: area=33,300 (median=100)

## Distribution Shift (First Half vs Second Half)
- First half (≤2005): mean=47,660.9, std=60,289.4
- Second half: mean=49,740.3, std=66,714.4

## Yearly Structural Break Signals
- Year 1998 median yield/area shift +67.1%
- Year 2007 median area shift -99.0%
- Year 2008 median area shift +7009.8%

## Weather Variable Ranges
- Temperature: 22.31°C – 32.0°C
- Precipitation: 0.79 – 987.54 mm
- Humidity: 4.0 – 93.0%

## Key Data Quality Concerns
1. **Annual-level weather only**: The dataset contains single annual averages for temperature, precipitation, and humidity. True crop yield is driven by intra-seasonal weather patterns (e.g., drought during flowering). This is a fundamental limitation — the model cannot capture sub-annual weather effects.
2. **Area/Yield units may be inconsistent**: Some district-year records show orders-of-magnitude differences in area and yield, suggesting possible unit changes or data entry errors (e.g., Ahmednagar 2007).
3. **Year 2005 appears absent** from several district-crop series.
4. **No independent validation data**: All data comes from a single source. Cross-referencing with ICRISAT or FAO data is recommended.
5. **Small sample size**: ~1,345 records across 30 districts × 3 crops × 18 years means many district-crop combinations have very few observations, limiting the reliability of district-specific predictions.

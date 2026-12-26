# Neighborhood Change, Rising Rents, and Residential Mobility: Evidence from New York City

## What neighborhood change means in this study

The study measures changes in the physical housing stock, vacancy, tenure, building form, educational composition and real household income. These are explicit predictors and descriptive classification dimensions, rather than treating neighborhood change as a title alone. It does not identify an urban renewal intervention.

## Data and additions

The sample compares 2010–2014 and 2015–2019 ACS five-year estimates on 2010 tract boundaries across all five boroughs. The analysis uses aggregate tract data.

The extension merges those data into all 1,934 retained baseline tracts, giving 3,868 tract-period observations and no additional complete-case attrition. The baseline already excludes censored rent medians and adjusts end-year dollars using national CPI-U.

## Six change indicators

| Indicator | Definition |
|---|---|
| Housing stock growth | 100 × (B25002_001E_later / B25002_001E_baseline − 1) |
| Vacancy-rate change | Later minus baseline of 100 × B25002_003E / B25002_001E |
| Renter-share change | Later minus baseline of 100 × B25003_003E / B25003_001E |
| Large-building-share change | Later minus baseline of 100 × (B25024_008E + B25024_009E) / B25024_001E; housing units in structures containing 20+ units |
| College-share change | Later minus baseline share of population age 25+ with bachelor degree or higher |
| Real income growth | 100 × [(later median household income / baseline median) / CPI ratio − 1] |

Changes in shares are measured in percentage points. Housing and income growth are percent changes. Large-building share measures housing-unit composition, not building height, land-use density, or new construction directly.

## Main findings

| Model | Predictor | Coefficient per 1 pp | HC3 p value | N |
|---|---|---:|---:|---:|
| rent_change_full | education_change | 0.238588 | 0.000290371 | 1934 |
| rent_change_full | real_income_growth | 0.270437 | 9.70249e-14 | 1934 |
| rent_change_full | renter_share_change | 0.170071 | 0.0032824 | 1934 |
| rent_change_full | large_building_change | -0.187660 | 0.00625355 | 1934 |
| rent_change_full | housing_growth | -0.032615 | 0.707937 | 1934 |
| rent_change_full | vacancy_change | 0.223869 | 0.113531 | 1934 |
| mobility_full | real_rent_growth | 0.016045 | 7.40597e-06 | 1934 |
| mobility_full | education_change | 0.091478 | 2.66022e-08 | 1934 |
| mobility_full | renter_share_change | 0.103581 | 1.86543e-10 | 1934 |

In the rent-growth model, a 10-pp larger increase in college share is associated with 2.39-pp greater real rent growth, and 10-pp greater real household-income growth is associated with 2.70-pp greater real rent growth. Housing-stock growth and vacancy-rate change do not show statistically clear independent associations. Thus, the results emphasize socioeconomic and tenure changes rather than claiming that building more housing or a renewal project raises rents.

In the mobility model, a 10-pp larger real rent increase is associated with 0.160-pp higher residential mobility. This estimate is 0.187 pp after trimming and 0.155 pp with baseline population weights. It supersedes the baseline-only 0.210-pp figure for the expanded specification. Both are associations, not causal effects. College share and renter-share changes are also positively associated with mobility in the full model.

All six change variables are jointly significant in the rent model (HC3 Wald chi-square test p < .001) and mobility model (p < .001). This is a joint association test and does not establish a particular causal pathway or a claim that every change variable is significant.

## Specifications and robustness

Real rent growth = six concurrent change indicators + baseline mobility + baseline renter share + log baseline income + baseline college share + log baseline population + baseline age 65+ share + log baseline median rent + four borough indicators.

Later-period mobility = real rent growth + six concurrent change indicators + baseline mobility + baseline renter share + log baseline income + baseline college share + log baseline population + baseline age 65+ share + four borough indicators.

The extension fits six models: two full-sample specifications, two trimmed specifications, and two population-weighted specifications. Trimming jointly restricts housing growth, real rent growth and real income growth to each variable’s 1st–99th percentile range, leaving 1,822 tracts. Population weighting uses baseline population. HC3 covariance and asymptotic normal inference are used throughout. Coefficients are independently checked against numpy.linalg.lstsq; all coefficients and joint tests are reported in the CSV/JSON outputs.

College-share associations with rent growth remain positive and significant under trimming (1.14-pp rent growth per 10-pp college-share increase, p = .024) and population weighting (1.48 pp, p = .014). The size changes across specifications. No multiple-testing adjustment or spatial standard-error correction is applied.

## Four descriptive neighborhood types

Each tract is categorized by above/below the sample median housing growth and above/below the sample median college-share change. These are transparent, relative descriptive categories; they are not official planning districts or a validated gentrification classification. Neither rent growth nor mobility is used to construct the categories. Income change is reported for each category but is not a classification input.

Cutoffs: housing growth 1.772%; college-share change 3.265 pp. Category statistics are unweighted means. Group contrasts are descriptive rather than adjusted causal effects.

## Interpretation limits

- ACS mobility is the share of current residents age 1+ who changed homes within the preceding year; it includes within-tract moves. It does not measure former residents leaving the neighborhood, eviction, or involuntary displacement.
- The change indicators and outcomes are measured over the same two periods. Reverse causality and common shocks are possible. Models are not difference-in-differences, do not identify an urban renewal treatment, and include borough rather than tract fixed effects.
- Contemporary socioeconomic variables can be mediators or jointly determined outcomes. The full mobility model estimates conditional associations, not a total causal rent effect.
- Controls for baseline rent and baseline socioeconomic levels reduce compositional differences but do not resolve regression-to-the-mean or measurement error in changes.
- Census housing-unit and vacancy estimates contain sampling error; they are not counts of construction permits, demolitions, zoning changes, or land redevelopment.
- Baseline rent censoring excludes some expensive neighborhoods. CPI-U is a national deflator. Published ACS sampling-error margins and spatial dependence are not modeled.

## Reproduce
Run `python -m pip install numpy pandas scipy` followed by `python analysis.py`. The script estimates six borough fixed-effects regressions from [tracts.csv](tracts.csv), one row per matched tract. See [all model results](all_urban_change_models.csv). The public data extract contains the regression inputs. It excludes the raw Census downloads.

Source: [American Community Survey five-year estimates](https://www.census.gov/programs-surveys/acs/data.html). Median rents and incomes use a national CPI-U adjustment of 255.657 / 236.736. Mobility is the percentage of residents aged one or older who lived elsewhere one year earlier. It does not track former residents who moved out.

# Neighborhood Change, Rising Rents, and Residential Mobility
### Evidence from New York City · 2010–2019

**Where did rents grow fastest, and did those neighborhoods also have more recent movers?** Across 1,934 matched census tracts, a 10-percentage-point increase in real rent growth was associated with a **0.16 percentage point higher mobility rate** after adjustment. The data show where recent movers live, but cannot identify households displaced by rising rents.

[Tract data](tracts.csv) · [Six regression models](all_urban_change_models.csv) · [Analysis](analysis.py) · [Figure code](figures.py)

## 1. How much did rents change?

![Brooklyn and Manhattan had median real rent growth above 10%, compared with 2.12% in Staten Island.](figures/boroughs.svg)

The median tract saw **8.58%** real rent growth. The borough figures summarize the distribution of tract growth rates. Each label includes the number of retained tracts. These figures do not estimate the rent change experienced by a typical renter.

## 2. Who lived in the faster-growing neighborhoods?

![Average mobility rises from 7.44% in the lowest rent-growth quintile to 10.10% in the highest.](figures/quintiles.svg)

The gap between the highest and lowest fifths was **2.66 percentage points**. This comparison mixes neighborhoods with different starting rents, incomes, tenure patterns and populations. It also compares groups, whereas the regression below uses a fixed 10-point difference in growth.

The first regression asks which changes accompanied rising rents. All six indicators enter together. The table scales each estimate to a ten-point difference in the corresponding indicator.

| Neighborhood change | Difference in real rent growth (pp) | 95% interval | p |
|---|---:|---:|---:|
| Housing stock growth | -0.33 | -2.03 to +1.38 | 0.708 |
| Vacancy share | +2.24 | -0.53 to +5.01 | 0.114 |
| Renter share | +1.70 | +0.57 to +2.83 | 0.003 |
| Share of units in 20+ unit buildings | -1.88 | -3.22 to -0.53 | 0.006 |
| College-educated share of adults aged 25+ | +2.39 | +1.10 to +3.68 | <0.001 |
| Real household income growth | +2.70 | +1.99 to +3.42 | <0.001 |

For example, a tract where the college-educated share rose by 12 points instead of 2 had **2.39 points higher predicted rent growth**, holding the remaining covariates fixed. Changes in housing stock and vacancy had wider intervals spanning zero.

## 3. How sensitive is the mobility estimate?

![All three adjusted mobility estimates are positive, ranging from 0.155 to 0.187 percentage points.](figures/robustness.svg)

| Specification | Tracts | Mobility difference (pp) | 95% interval | p |
|---|---:|---:|---:|---:|
| Equal weight per tract | 1,934 | 0.160 | 0.090–0.231 | <0.001 |
| Trimmed tails | 1,822 | 0.187 | 0.047–0.328 | 0.009 |
| Baseline population weights | 1,934 | 0.155 | 0.069–0.241 | <0.001 |

Trimming removes tracts outside the 1st–99th percentile range on any of housing stock growth, real rent growth or real income growth. The direction persists, although trimming reduces precision.

## Data and estimation

The [ACS five-year estimates](https://www.census.gov/programs-surveys/acs/data.html) cover 2010–14 and 2015–19. Matching by tract GEOID gives 3,868 tract-period records. The published extract has **one row per tract** with both periods summarized. The sample excludes censored median rents. Dollar growth uses 100 × (later median / earlier median × 236.736 / 255.657 − 1), based on national [CPI-U](https://www.bls.gov/cpi/).

| Input | Construction |
|---|---|
| Gross rent and household income | ACS B25064 and B19013, inflation-adjusted growth |
| Mobility | 100 × (1 − same-house residents / residents age 1+), B07003, later period |
| Housing structure | B25002 total units and vacancy, B25024 units in buildings with 20+ units |
| Tenure and education | B25003 renter share of occupied units, B15003 bachelor's degree or higher |
| Demographics | B01003 population, B01001 share age 65+ |

**Rent model.** Regress real rent growth on the six changes, baseline log rent and the common controls. **Mobility model.** Regress later mobility on real rent growth, the six changes and common controls. Both use borough fixed effects, baseline mobility, renter share, log income, college share, log population and age 65+ share. Adjusted here means conditional on those variables. The full models explain 24.2% and 43.1% of sample variance respectively.

The HC3 standard errors allow unequal error variance across tracts. They do not capture spatial dependence or ACS sampling uncertainty. Selective migration can change both rents and neighborhood composition. The estimates cannot establish causation.

## Reproduce from the published extract

Run from the repository root with Python 3. The scripts regenerate the six model tables, combined results and three figures. The extract starts after ACS cleaning.

```bash
python -m pip install numpy pandas scipy matplotlib
python analysis.py
python figures.py
```

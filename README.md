# Neighborhood Change, Rising Rents, and Residential Mobility
**Evidence from New York City, 2010–2019**

Across 1,934 New York City census tracts, a 10-percentage-point difference in real rent growth was associated with a 0.16-percentage-point difference in residential mobility after adjustment. Tracts with faster rent growth had higher mobility in 2015–19, even though average mobility declined in all five rent-growth groups.

[Tract data](tracts.csv)　·　[Regression tables](all_urban_change_models.csv)　·　[Analysis code](analysis.py)　·　[Figure code](figures.py)

The American Community Survey tells us where recent movers live. It cannot tell us which former residents left because they could no longer afford their homes.

![Median real rent growth and the middle half of tracts in each borough](figures/boroughs-white.png)

**Brooklyn and Manhattan were nearly tied.** Their median tracts recorded roughly 10% real rent growth, compared with 8.58% across the city sample. Staten Island had the lowest median, but the middle half of its tracts ranged from a 5.41% drop to a 16.81% increase.

![Mobility in both survey periods, grouping tracts by growth in inflation-adjusted rent](figures/quintiles-white.png)

**The gap widened.** The highest and lowest fifths started 1.51 percentage points apart. By 2015–19, the gap was 2.66 points. The lowest fifth saw a 1.26-point decline in mobility, while the highest fifth saw a decline of just 0.11 points.

Each tract stays in the same group for both periods. The chart gives every tract equal weight. PP denotes percentage points.

![Regression estimates for a ten-point difference in real rent growth, with 95 percent confidence intervals](figures/robustness-white.png)

**How much of the association remains after adjustment?** Compare two otherwise similar tracts in the same borough where real rents rose by 15% and 5%. The model predicts a **0.16 percentage point** higher mobility rate in the first tract. This comparison holds baseline mobility and other measured characteristics constant. It does not establish that higher rents caused more moves.

---

## Research notes

<details>
<summary><strong>Which neighborhood changes tracked rent growth?</strong></summary>

Each row shows the estimated difference in real rent growth for a ten-point increase in one indicator, holding the other variables fixed.

| Neighborhood change | Difference in real rent growth (pp) | 95% interval | p |
|---|---:|---:|---:|
| Housing stock growth | -0.33 | -2.03 to +1.38 | 0.708 |
| Vacancy share | +2.24 | -0.53 to +5.01 | 0.114 |
| Renter share | +1.70 | +0.57 to +2.83 | 0.003 |
| Share of units in 20+ unit buildings | -1.88 | -3.22 to -0.53 | 0.006 |
| College-educated share of adults aged 25+ | +2.39 | +1.10 to +3.68 | <0.001 |
| Real household income growth | +2.70 | +1.99 to +3.42 | <0.001 |

For example, a tract where the college-educated share rose by 12 points instead of 2 had **2.39 points higher predicted rent growth**, holding the remaining covariates fixed. Changes in housing stock and vacancy had wider intervals spanning zero.

</details>

<details>
<summary><strong>Data sources, sample selection and model specifications</strong></summary>

The matched sample includes 706 tracts in Brooklyn, 617 in Queens, 325 in the Bronx, 180 in Manhattan and 106 on Staten Island.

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

</details>

<details>
<summary><strong>Robustness checks and replication instructions</strong></summary>

The full model uses 1,934 tracts. Trimming excludes observations outside the 1st–99th percentile range on any of housing growth, real income growth or real rent growth, retaining 1,822 tracts. The weighted model uses all 1,934 tracts and weights each by baseline population.

Run these commands from the repository root with Python 3 to regenerate the six regression tables and three PNGs from the cleaned extract.

```bash
python -m pip install numpy pandas scipy cairosvg
python analysis.py
python figures.py
```

</details>

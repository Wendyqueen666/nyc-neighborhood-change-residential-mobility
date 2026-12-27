# Transport accessibility, house prices and affordability in Greater London

[Open all 19 figures individually](../FIGURES.md)
**2015 · 4,714 small areas with observed prices · 32 boroughs with reported affordability ratios**

A ten-point difference in the public transport accessibility index (PTAI) corresponded to **11.65% higher median sale prices** across London. Comparing areas within the same borough reduced the estimated difference to **0.99%**, with a 95% interval from −2.02% to +4.09%.

![Neighbourhood maps of transport accessibility and sale prices](./geography.png)

[Open full-size PNG](https://raw.githubusercontent.com/Wendyqueen666/nyc-neighborhood-change-residential-mobility/planning-research/london/geography.png)

## Two distinct comparisons

Both maps use 2011 Lower-layer Super Output Areas and fixed class boundaries. TfL reports a continuous average accessibility index and an ordinal PTAL band. Regressions use the index. The 2015 Land Registry extract has a usable median price for 4,714 of 4,835 areas. Each observation receives equal weight.

![Price coefficients and confidence intervals](./estimates.png)

[Open full-size PNG](https://raw.githubusercontent.com/Wendyqueen666/nyc-neighborhood-change-residential-mobility/planning-research/london/estimates.png)

| Specification | Areas | Price difference per 10 PTAI points | 95% interval |
|---|---:|---:|---:|
| Unadjusted | 4,714 | +11.65% | +5.42 to +18.25% |
| Borough fixed effects | 4,714 | +0.99% | −2.02 to +4.09% |
| Add density and centrality | 4,714 | −1.90% | −4.31 to +0.57% |
| Same controls, at least 20 sales | 2,520 | −2.94% | −5.35 to −0.47% |

The outcome is log median sale price. Reported differences use 100 × (exp(β) − 1). The full model controls for log 2011 population density and linear and squared distances in kilometres from the tract centroid to a central London reference point (British National Grid 530000, 180000). Intervals use t inference clustered by local authority (33 clusters including the City). The high-sales restriction changes the sample substantially. The sign and magnitude depend on specification and sales mix.

![Borough affordability and transport access](./affordability.png)

[Open full-size PNG](https://raw.githubusercontent.com/Wendyqueen666/nyc-neighborhood-change-residential-mobility/planning-research/london/affordability.png)

**Affordability requires earnings data.** Across 32 boroughs, median neighbourhood PTAI and the median house-price-to-residence-based-earnings ratio had a Spearman correlation of 0.756. The City of London lacks a published ratio. No borough income value was imputed to households. Housing type, tenure and unmeasured amenities may explain part of the patterns.

[Area extract](areas.csv) · [Borough ratios](boroughs.csv) · [Regression output](models.csv) · [Python](../study.py) · [Exact source files](../sources.json)

Data: [Transport for London](https://data.london.gov.uk/dataset/public-transport-accessibility-levels), [HM Land Registry](https://data.london.gov.uk/dataset/average-house-prices-by-borough-ward-msoa-and-lsoa-2jkxd), [earnings ratios](https://data.london.gov.uk/dataset/ratio-of-house-prices-to-earnings-borough-2z04n) and [GLA boundaries](https://data.london.gov.uk/dataset/statistical-gis-boundary-files-for-london-20od9). Contains public sector information licensed under the Open Government Licence v3.0. Contains National Statistics data and OS data © Crown copyright and database right 2011.

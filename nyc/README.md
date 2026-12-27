# Neighbourhood change, rising rents and residential mobility in New York City

[Open all 19 figures individually](../FIGURES.md)
[Original analysis and six regression models](https://github.com/Wendyqueen666/nyc-neighborhood-change-residential-mobility/tree/main) · [Tract data](../tracts.csv) · [Python](../study.py)

The [original study](https://github.com/Wendyqueen666/nyc-neighborhood-change-residential-mobility) compared the 2010–14 and 2015–19 American Community Survey periods. In 1,934 matched tracts, a ten-point difference in real rent growth corresponded to a 0.16 percentage point difference in the rate of recent movers after adjustment. The measure describes current residents. It cannot identify who was displaced.

## Spatial extension
![Rent growth and recent movers](./spatial.png)

[Open full-size PNG](https://raw.githubusercontent.com/Wendyqueen666/nyc-neighborhood-change-residential-mobility/planning-research/nyc/spatial.png)

![Sensitivity to neighbourhood definitions](./clustering.png)

[Open full-size PNG](https://raw.githubusercontent.com/Wendyqueen666/nyc-neighborhood-change-residential-mobility/planning-research/nyc/clustering.png)

Rent growth showed **weak positive spatial clustering**. With eight nearest neighbours, global Moran’s I was 0.0406 (one-sided permutation p = 0.001). Capping the tails at the 1st and 99th percentiles raised I to 0.0666. Results remained positive with four or twelve neighbours.

The analysis joins [2010 tract boundaries](https://data.cityofnewyork.us/d/bmjq-373p) by GEOID, projects centroids to UTM zone 18N and gives each of the k nearest sampled neighbours weight 1/k. The test uses 999 random permutations and a plus-one correction. Straight-line distance can connect tracts across water. The map shows observed growth, not local significance tests.

## Does the mobility association vary across tracts?
The expanded model adds interactions between rent growth and two tract characteristics to the original borough-adjusted specification. The first flags tracts below the sample median of baseline household income. The second measures housing stock growth relative to its sample median.

Neither interaction yielded clear evidence of slope differences (HC3 p = 0.777 for income and 0.162 for stock growth). Excluding the outer 1% of rent growth on each side retained 1,894 tracts and gave similar conclusions. HC3 does not adjust for residual spatial dependence.

[Spatial tests](moran.csv) · [Interaction results](interactions.csv) · [Original source links](../sources.json)

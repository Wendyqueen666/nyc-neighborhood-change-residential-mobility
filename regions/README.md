# Industrial specialisation, employment growth and regional productivity in the UK

[Open all 19 figures individually](../FIGURES.md)
**Independent quantitative project · 1998–2019 · 12 ITL1 regions · 16 industry groups**

If each industry had grown at its national rate from 2009 to 2019, London would have gained about 669,000 jobs. Its observed gain was 1.09 million. The difference represents **9.12 percentage points of starting employment**. In the North East, actual growth fell 10.69 points below the same industry-based benchmark.

![Shift-share employment growth gaps by region](./shift.png)

[Open full-size PNG](https://raw.githubusercontent.com/Wendyqueen666/nyc-neighborhood-change-residential-mobility/planning-research/regions/shift.png)

## How the benchmark works

For each region, multiply each sector’s 2009 jobs by that sector’s UK employment growth rate. Sum these expected gains and subtract them from actual job gains. Divide the difference by starting regional employment. The gap includes every influence beyond national sector growth, including local shocks, workforce changes and measurement error.

## Does specialisation predict subsequent growth?

For each of 4,224 region–industry–year cells, the location quotient (LQ) divides the sector’s regional job share by its UK share. Values above one denote above-average specialisation. Aggregate service totals are excluded to prevent double counting.

![Employment and output per hour regression intervals](./growth.png)

[Open full-size PNG](https://raw.githubusercontent.com/Wendyqueen666/nyc-neighborhood-change-residential-mobility/planning-research/regions/growth.png)

We regress annualised log changes in jobs or real output per hour on log initial LQ, controlling for separate region, industry and year effects. For a 10% higher LQ the reported difference is the coefficient multiplied by ln(1.1). The one-year models use 4,032 observations, the three-year models 3,648.

| Horizon | Job growth | Output per hour growth |
|---|---:|---:|
| One year | −0.257 | +0.243 |
| Three years, annualised | −0.175 | +0.165 |

Units are 100 times annual log changes. The one-year productivity estimate has p = 0.049, compared with p = 0.062 over three years. Excluding London changes the magnitudes. Only 12 regional clusters support the t-based intervals, and initial employment enters both LQ and subsequent growth. These results warrant caution about mean reversion and do not establish agglomeration effects.

[Panel](panel.csv) · [Shift-share results](shift_share.csv) · [Eight regressions](models.csv) · [Python](../study.py) · [Source URLs](../sources.json)

Source: [Office for National Statistics, Region by industry labour productivity](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/datasets/industrybyregionlabourproductivity), 1998–2019 edition. Productivity jobs and chained-volume output per hour in 2018 pounds. Contains public sector information licensed under the Open Government Licence v3.0.

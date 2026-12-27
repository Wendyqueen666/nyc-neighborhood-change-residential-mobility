# Urban planning and regional economics

[Open all 19 figures individually](FIGURES.md)
Three studies examine how the geographic unit of analysis changes what we can conclude from public data.

| Research question | Evidence | Results |
|---|---|---|
| Do better-connected neighbourhoods have higher sale prices? | 4,714 London areas, 2015 | [Transport access and housing](london/) |
| Where did employment outpace a national industry benchmark? | 12 UK regions × 16 industries, 1998–2019 | [Regional specialisation](regions/) |
| Did neighbouring tracts experience similar rent growth? | 1,934 New York City tracts, 2010–19 | [Rent growth and spatial clustering](nyc/) |

## Replication
Download this branch and run the following from its root. Python 3.11+, curl and internet access are required. Tested package versions are in [requirements.txt](requirements.txt).

```bash
python -m pip install -r requirements.txt
python study.py
```

[study.py](study.py) downloads missing files listed in [sources.json](sources.json), checks geographic joins and runs the regressions. [charts.py](charts.py) runs at the end of that script. The NYC analysis starts from the original [tract extract](tracts.csv). Processed data and model tables are provided alongside each study. To check the input vintage, run `sha256sum -c checksums.txt` after downloading. Data providers may revise source files.

The analyses use aggregate data. They do not estimate the causal effects of a new station, an industrial strategy or a redevelopment project.

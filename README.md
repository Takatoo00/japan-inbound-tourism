# Who really visits Japan? Visitors per head, recovery after COVID and seasonality

<!-- One-sentence summary: what you found, with one number. -->
_TODO: one-sentence summary of the main finding._

![Visits per 1,000 residents vs GDP per capita](figures/fig2_income_scatter.png)

## Question

Once population is taken into account, which countries visit Japan most, when do they travel, and how far have they recovered from COVID?

Raw arrival counts are dominated by large neighbours. Looking per head, against income, against each market's pre-COVID path and by month shows where (and when) marketing effort is likely to pay off.

## Key findings

<!-- 3 bullets, each with a number and the figure it comes from. -->
- _TODO (Fig 2)_
- _TODO (Fig 3: seasonal groups)_
- _TODO (Fig 4 / Table 1: recovery)_

## Data

| File (`data/raw/`) | Source | How to get it |
|---|---|---|
| `jnto_monthly_2003_2026.xlsx` | Japan National Tourism Organization (JNTO), visitor arrivals by nationality and month (国籍/月別 訪日外客数) | https://www.jnto.go.jp/statistics/data/visitors-statistics/ |
| `jnto_purpose_2004_2025.pdf` | JNTO, visitor arrivals by nationality and purpose of visit (国籍/目的別 訪日外客数), PDF only | same page |
| `jnto_purpose_2025.csv` | 2025 page of the PDF above as a table | `python scripts/extract_purpose_2025.py` |
| `population.csv`, `gdp_pc.csv`, `wb_countries.csv` | World Bank WDI (SP.POP.TOTL, NY.GDP.PCAP.CD) and country list | `python scripts/fetch_worldbank.py` |

Source credit: Japan National Tourism Organization (JNTO); World Bank World Development Indicators.

## Methods

- **Data handling:** one long table (market × year × month) built from 23 yearly sheets; checks with `assert` stop the run if totals, months or joins are wrong
- **Name matching:** JNTO names → World Bank names with thefuzz and recordlinkage (Jaro–Winkler); disagreements resolved by hand and logged in `output/mapping_audit.csv`
- **Regression:** visits per head vs GDP per capita (log–log, least squares with SE band); permutation-test p-value; Kendall's tau
- **Clustering:** k-means on each market's monthly share of yearly arrivals (12 features), to find markets with similar seasons
- **Trend fitting:** each market's 2015–19 exponential growth path, extended to 2025 with ±1σ prediction error
- **Visualisation:** line, scatter with fit, grouped bar + heatmap, scatter with error bars

## How to run

```bash
pip install -r requirements.txt
python scripts/fetch_worldbank.py        # World Bank files -> data/raw/
python scripts/extract_purpose_2025.py   # PDF page for 2025 -> CSV
```

Then open `analysis.ipynb` and run all cells. Figures go to `figures/`, tables and the tidy dataset to `output/`.

## Repository structure

```
analysis.ipynb          main analysis (steps S0-S12)
scripts/                one-off data preparation
data/raw/               input data
figures/                saved figures
output/                 tables, tidy dataset, name-matching audit
```

## Assumptions and limitations

- Visitor arrivals count entries, not people; residents of Japan are excluded (JNTO definition).
- Taiwan is not in the World Bank data, so it is left out of the per-head analysis and clustering.
- Population and GDP are for the same year as the arrivals; GDP per capita is in current US$, so exchange rates move it.
- The growth-path ratio assumes the 2015–19 growth rate would have continued.
- South Korea's 2019 figure was already depressed by a diplomatic dispute, so its ratio to 2019 looks high.
- About 30 markets: small samples for the regression and the clustering.

## Notes and reflections

<!-- Be honest about where a method helped and where it didn't. Edit after the real run. -->
- Name matching: with about 30 markets a hand-made table would have been enough; I built an automatic match + manual check so the same steps work for hundreds of names.
- Markets above the income line in Fig 2 are all nearby Asian markets, so distance explains much of the gap; adding distance to the model is the next step.
- k-means on seasonal profiles gave readable groups, but the silhouette score was modest (_TODO_), so the group borders are not sharp.
- _TODO: anything else you would do differently._

## AI use

_TODO: one sentence, e.g. "Claude (Anthropic) was used to help plan the analysis and to explain and check code."_

## Author

Takato Sawano — MSc Data Science, University of Hertfordshire. _TODO: LinkedIn / email_

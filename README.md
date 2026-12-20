# Poverty index: a Looker thesis, rebuilt

**Live dashboard:** [US poverty index by county](https://california-ash.github.io/ash-looker-thesis/)

This started as my Spring 2018 thesis project: a poverty index built in Looker that compared poverty, income, rent and home values across US counties and zip codes. In 2026 I rebuilt it as a standalone dashboard with current Census Bureau data, keeping the dashboard designs from the original presentation.

## What's in the dashboard

**The whole country**
- **Summary tiles:** the typical county's poverty rate, how many counties are at 20% or more, and how many improved since 2016.
- **By Country:** a poverty-by-state map with the ten poorest and ten richest states.
- **Every County:** a zoomable county heatmap you can color by poverty, change since 2016, child poverty, income, rent or home value.
- **Poverty against cost and income:** a scatter plot of every county.
- **Highest poverty counties:** a sortable table.

**County dashboard (Rich Burg, Poor Burg)**
Click a county on the map or in the table, or search for one, to open its own dashboard:
- tiles for poverty, earnings, rent and home value, each with a plain-language explanation
- poverty in 2016 against 2025
- rent over time
- side-by-side bars for six measures, against the typical US county

Add up to four counties to compare them, each in its own color.

## What changed from 2018

| | 2018 (Looker) | 2026 rebuild |
|---|---|---|
| Poverty and income | 2016-era public data | Census SAIPE 2025, compared with 2016 |
| Rent, home value, earnings | Zip-level medians | American Community Survey 2020–2024 county figures |
| Matching places | By county name, which mixed up same-named counties in different states | By FIPS code, a unique ID for each county |
| Rent over time | — | ACS 5-year releases ending 2016 and 2019–2024 |
| IRS zip code income | Included | Dropped, since zip codes don't line up with counties |

## Repository layout

- `*.lkml`: the original 2018 LookML project, kept as it was.
- `index.html`: the public page that GitHub Pages serves. It's built from the dashboard page by `rebuild/scripts/build_site.py`; edit the dashboard page, then run that script, rather than editing this file.
- `rebuild/dashboard/index.html`: the dashboard page itself, written for Claude's dashboard runtime.
- `rebuild/site/`: what lets that page run as a plain web page: `dash-shim.js` (data loading and the `dash` helpers), `theme.css` (colors, type and spacing) and a copy of d3.
- `rebuild/data/`: the cleaned datasets and pre-drawn map shapes the dashboard uses.
- `rebuild/scripts/`: the scripts that download and build them.
  - `fetch.sh` downloads the raw Census files.
  - `merge.py` and `csv.py` build the county table.
  - `states.py` builds the state table.
  - `rent.py` builds the rent history.
  - `geo2.mjs` draws the map shapes.

## Sources

- U.S. Census Bureau, Small Area Income and Poverty Estimates (SAIPE), 2016 and 2025.
- U.S. Census Bureau, American Community Survey 5-year estimates, tables B01003, B17001, B19013, B20002, B25064 and B25077.
- U.S. Census Bureau, 2024 cartographic boundary files (1:20,000,000).

# Findings: life expectancy gaps between UK local areas, 2023 to 2025

Question: is the gap between the UK's local areas wider than before the pandemic, and where is it widest?
Short answer: yes on the official measure (about 0.6 years for men, 0.7 for women versus 2017 to 2019), but the widening is modest, the extreme-to-extreme range has not widened, and the male gap is back at about its 2001 to 2003 level. The lowest-ranked areas are concentrated in Scotland.

## Headline check
| | Official (ONS bulletin) | Rebuilt (analysis.py) | Match |
|---|---|---|---|
| Male gap, 2.5th to 97.5th percentile, 2023 to 2025 | 7.0 years | 7.02 | Yes |
| Female gap, same measure | 6.1 years | 6.12 | Yes |
| Change vs 2017 to 2019 (male / female) | +0.6 / +0.7 | +0.61 / +0.71 | Yes |
| Highest male / female | Hart 83.6 / Richmond upon Thames 87.2 | same | Yes |
| Lowest male / female | Blackpool 74.2 / Glasgow City 79.1 | same | Yes |
| Share of areas at or above 2017 to 2019 level (male / female) | 52% / 74% | 57.9% / 76.0% | No (see below) |

The last row differs: official figures follow ONS's own comparison (likely accounting for statistical significance; this is an inference, not stated in the release text I read). My figure is the raw share of 359 areas whose point estimate is at or above 2017 to 2019. I do not use it as a headline. Local areas are the 359 districts, unitary authorities, boroughs, council areas and Northern Ireland districts, with sheet "1", age group "<1". Counties, combined authorities, regions, health boards and countries are excluded. The official source for the 2023 to 2025 data is the dataset file labelled "provisional" in its URL.

## Finding 1: The gap is wider than before the pandemic, on the official measure
Function: `gap()` and the `g` table (percentile gap by sex and period).
- Men: 6.41 years (2017 to 2019), 7.10 (2020 to 2022, series peak), 7.02 (2023 to 2025).
- Women: 5.41 years (2017 to 2019), 6.01 (2020 to 2022), 6.20 (2022 to 2024, series peak), 6.12 (2023 to 2025).
- Gap has not narrowed since 2020 to 2022 (men -0.08, women +0.11).
Caveat: area estimates carry sampling uncertainty, and a percentile gap moves by a tenth or two between periods by chance. Overlapping three-year periods are not independent.

## Finding 2: For men this is a return to old levels as much as a new widening
Male gap was 6.43 in 2001 to 2003 and as low as 5.80 in 2013 to 2015, peaking at 6.81 in 2006 to 2008 and 2007 to 2009. So 7.02 is the highest in the series bar 2020 to 2022 and 2019 to 2021 (6.91) is below it. For women the gap rose from 5.01 (2001 to 2003) to 6.12, a longer drift upward that began before the pandemic (5.41 in 2017 to 2019 against 4.81 at its 2009 to 2011 low).
Caveat: the choice of 2017 to 2019 as baseline matters; the gap for men was already above its 2013 to 2015 trough.

## Finding 3: The range from the very best to the very worst area has not widened
Function: `max_min` in `g`. Men: 9.6 years (2017 to 2019) to 9.4 (2023 to 2025), -0.2. Women: 8.7 to 8.1, -0.6. The inter-quartile range rose (men 2.45 to 2.60, women 2.10 to 2.40) and standard deviation rose (men 1.71 to 1.85, women 1.48 to 1.62). So the middle of the distribution has spread; the extreme tails have not. Max-min depends on two areas only, so it is the least stable measure.
Reading: the conservative claim is that spread widened modestly, not that the extremes pulled apart.

## Finding 4: Where it is widest: the bottom is Scottish, the top is English
Functions: top/bottom tables in analysis.py output; chart-2 and chart-3.
- Of the 10 lowest-ranked areas for men, 7 are in Scotland, 2 in England, 1 in Wales; for women 7 Scotland, 2 Wales, 1 England. All 10 highest are in England for both sexes.
- Lowest men: Blackpool 74.2 (73.6 to 74.8), Merthyr Tydfil 74.4, Glasgow City 74.6. Lowest women: Glasgow City 79.1, East Ayrshire 79.2, North Lanarkshire 79.2.
- Highest men: Hart 83.6, Kensington and Chelsea 83.5, Richmond upon Thames 83.2. Highest women: Richmond upon Thames 87.2, Kensington and Chelsea 87.1.
- Men: gap between Hart and Blackpool 9.4 years. Women: Richmond upon Thames versus Glasgow City 8.1.
- Within countries (5th to 95th percentile gap, 2023 to 2025, men): Scotland 5.52, England 5.30, Wales 4.83, Northern Ireland 3.15. Women: Scotland 5.20, England 4.83, Wales 3.94, Northern Ireland 3.05. Within-country gaps for women grew in all four nations from 2017 to 2019 (England 4.30 to 4.83, Scotland 4.27 to 5.20).
Caveat: Wales (22 areas) and Northern Ireland (11) are small samples; confidence intervals of neighbouring areas overlap, so rankings of adjacent areas are not reliable. Blackpool's and Merthyr Tydfil's male intervals overlap (Blackpool 73.6 to 74.8; Merthyr Tydfil 74.4 with 95% interval 73.4 to 75.4). Merthyr Tydfil male life expectancy fell from 76.6 (2017 to 2019) to 74.4 (2023 to 2025).

## Finding 5: Women in the best-off areas recovered more than those in the worst-off
Function: decile comparison in analysis.py. Change from 2017 to 2019 to 2023 to 2025 for women: lowest-decile areas (by 2017 to 2019 level) +0.08 years on average, highest-decile +0.26. For men: -0.08 versus +0.06. Mean male change by country: England +0.07, Scotland +0.07, Wales -0.11, Northern Ireland -0.02. Largest male falls: Merthyr Tydfil -2.2, North East Lincolnshire -1.7. Largest female fall: Na h-Eileanan Siar -2.0 (a small-population area, so volatile).
Caveat: decile means are subject to regression to the mean (areas selected for low values tend to bounce); the male difference is small relative to uncertainty. English regional averages barely moved (for example North East men 78.0 to 78.0; London women 84.4 to 85.0), so the widening is within-region as well as between.

## What the data cannot tell you
- Why gaps widened. This is life expectancy at birth, a period measure built from deaths and population estimates; it does not identify causes (COVID-19, deprivation, health services, migration, population estimate revisions).
- Whether individual areas truly differ: many neighbouring areas have overlapping confidence intervals.
- Anything about differences within an area (neighbourhoods, ethnic groups, income groups).
- How a person born today will live: period life expectancy assumes current mortality persists.
- The 2023 to 2025 file is marked provisional in its URL, so figures could be revised.
- Areas are of very different population size and boundaries change over time; small areas are noisy. My analysis weights every area equally.
- The share-above-pre-pandemic figure is not reproduced exactly (see headline check).

## Sources
- Release: https://www.gov.uk/government/statistics/life-expectancy-for-local-areas-of-the-uk-between-2001-to-2003-and-2023-to-2025
- Official main points (ONS bulletin): https://www.ons.gov.uk/peoplepopulationandcommunity/healthandsocialcare/healthandlifeexpectancies/bulletins/lifeexpectancyforlocalareasoftheuk/between2001to2003and2023to2025
- Data file: https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/healthandsocialcare/healthandlifeexpectancies/datasets/lifeexpectancyforlocalareasoftheuk/between2001to2003and2023and2025provisional/lifeexpectancylocalareasuk.xlsx

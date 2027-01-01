# Over-65s and under-18s in the UK: where the lines have already crossed

**Question:** when will people aged 65 and over outnumber under-18s in the UK, and where has it already happened?

**Short answer:** by mid-2025 it had already happened in 191 of 361 council areas, up from 85 in 2011, and in Wales and Scotland as a whole. For the UK, the ONS projection crosses in early 2027. Starting from the newer mid-2025 estimate, the crossing moves to around autumn 2026.

| File | What it is |
|---|---|
| `analysis.py` | Downloads three ONS files, prints every figure and draws the charts |
| `run-log.txt` | The script's output |
| `areas_by_year.csv` | Every council area: counts in 2011 and 2025, ratio, and the first year (from 2011) that over-65s were ahead |
| `findings.md` | Headline check, findings with caveats, what the data cannot tell you |
| `charts/` | The three charts |

Sources: Office for National Statistics, [population estimates for the UK](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/datasets/populationestimatesforukenglandandwalesscotlandandnorthernireland) (mid-2025 edition) and [2024-based national population projections](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationprojections/datasets/z1zippedpopulationprojectionsdatafilesuk). Council areas use April 2023 boundaries. `first_year_ahead` of 2011 means 2011 or earlier.

# UK stats stories

Data-led articles built from UK official statistics. Each folder is one story: the script that reproduces every figure and chart from the official data file, the analysis notes, and the charts.

| Story | Data | Folder |
|---|---|---|
| Ketamine among children in drug and alcohol treatment, England, 2025 to 2026 | OHID, Children's substance misuse treatment 2025 to 2026 | [ketamine-children-2025-26](ketamine-children-2025-26/) |
| The life expectancy gap between the UK's local areas, 2023 to 2025 | ONS, Life expectancy for local areas of the UK | [life-expectancy-uk-2023-25](life-expectancy-uk-2023-25/) |

## Rerunning a story

Each script downloads its own data from the official source, then prints every figure and redraws the charts.

```bash
pip install pandas matplotlib openpyxl odfpy
cd <story-folder>
python3 analysis.py
```

## Data licence

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

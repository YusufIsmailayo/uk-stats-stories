# UK stats stories

Data-led articles built from UK official statistics. Each folder is one story: the script that reproduces every figure and chart from the official data file, the analysis notes, and the charts.

| Story | Data | Folder |
|---|---|---|
| Ketamine among children in drug and alcohol treatment, England, 2025 to 2026 | OHID, Children's substance misuse treatment 2025 to 2026 | [ketamine-children-2025-26](ketamine-children-2025-26/) |
| The life expectancy gap between the UK's local areas, 2023 to 2025 | ONS, Life expectancy for local areas of the UK | [life-expectancy-uk-2023-25](life-expectancy-uk-2023-25/) |
| Real pay, a register error, and the check that could not settle it, 2026 | ONS, Average weekly earnings; ONS and HMRC, PAYE Real Time Information | [pay-growth-register-error-2026](pay-growth-register-error-2026/) |

## Rerunning a story

Each script gets its data from the official source, then prints every figure and redraws the charts. Where a source is overwritten every month, the folder keeps a dated copy of the figures used.

```bash
pip install pandas matplotlib openpyxl odfpy
cd <story-folder>
python3 analysis.py
```

## Data licence

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

# UK stats stories

Data-led articles built from UK official statistics. Each folder is one story: the script that reproduces every figure and chart from the official data file, the analysis notes, and the charts.

| Story | Data | Folder | Article |
|---|---|---|---|
| Ketamine among children in drug and alcohol treatment, England, 2025 to 2026 | OHID, Children's substance misuse treatment 2025 to 2026 | [ketamine-children-2025-26](ketamine-children-2025-26/) | [Medium, 16 December 2026](https://medium.com/@yusufismail_91982/fewer-children-in-treatment-named-ketamine-more-said-it-was-the-main-problem-c6f09ce4508d) |
| The life expectancy gap between the UK's local areas, 2023 to 2025 | ONS, Life expectancy for local areas of the UK | [life-expectancy-uk-2023-25](life-expectancy-uk-2023-25/) | [yusufismail.co.uk, December 2026](https://yusufismail.co.uk/stories/life-expectancy) |
| Real pay, a register error, and the check that could not settle it, 2026 | ONS, Average weekly earnings; ONS and HMRC, PAYE Real Time Information | [pay-growth-register-error-2026](pay-growth-register-error-2026/) | [Medium, 26 December 2026](https://medium.com/@yusufismail_91982/real-pay-fell-by-0-1-the-possible-error-is-twice-that-91ab38fcff01) |
| Over-65s and under-18s in the UK: where the lines have already crossed, 2011 to 2025 | ONS, Population estimates for the UK (mid-2025); ONS, 2024-based national population projections | [over-65s-crossover-2025](over-65s-crossover-2025/) | [Medium, 1 January 2027](https://medium.com/@yusufismail_91982/over-65s-may-already-outnumber-children-in-the-uk-in-most-council-areas-they-do-87aba387972a) |

## Rerunning a story

Each script gets its data from the official source, then prints every figure and redraws the charts. Where a source is overwritten every month, the folder keeps a dated copy of the figures used.

```bash
pip install pandas matplotlib openpyxl odfpy
cd <story-folder>
python3 analysis.py
```

## Data licence

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

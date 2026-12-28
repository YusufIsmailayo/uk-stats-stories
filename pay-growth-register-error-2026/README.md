# Real pay, a register error, and the check that could not settle it

**Read the article:** [Real pay fell by 0.1%. The possible error is twice that.](https://medium.com/@yusufismail_91982/real-pay-fell-by-0-1-the-possible-error-is-twice-that-91ab38fcff01) (Medium, 26 December 2026)

**Question:** ONS says a change to HMRC payroll records may have understated pay growth by around 0.2 percentage points in 2026. Could comparing the two official pay measures have caught it?

**Short answer:** not reliably. The gap between the two measures had already ranged from -2.0 to +1.7 points before 2026. Across 12 versions of a simple alarm, a planted 0.2 point error set it off 30% of the time on average, against 24% with no error at all. The error still matters: real total pay growth was -0.1% in August to October 2026, smaller than the possible error.

| File | What it is |
|---|---|
| `analysis.py` | Prints every figure, runs the alarm test and draws the charts. Add `--latest` to use today's figures |
| `pay-series-2026-12-15.csv` | The ONS series as published on 15 December 2026. ONS replaces them monthly, so this copy keeps the results reproducible |
| `run-log.txt` | The script's output |
| `findings.md` | Headline check, findings with caveats, what the data cannot tell you |
| `charts/` | The three charts |

Sources: ONS, [Average weekly earnings in Great Britain](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/bulletins/averageweeklyearningsingreatbritain/december2026); ONS and HMRC, [Earnings and employment from PAYE RTI, UK](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/bulletins/earningsandemploymentfrompayasyouearnrealtimeinformationuk/december2026); ONS, [Consumer price inflation](https://www.ons.gov.uk/economy/inflationandpriceindices/bulletins/consumerpriceinflation/november2026); [joint ONS and HMRC statement](https://blog.ons.gov.uk/2026/12/15/joint-ons-and-hmrc-statement-on-issue-with-data-feed-into-idbr/), 15 December 2026.

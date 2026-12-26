# Findings: the pay growth error and whether a simple check could have caught it

## Headline check
- Three months to October 2026: total pay growth published 3.3%, rebuilt 3.31%; regular pay published 3.4%, rebuilt 3.36%. **Match: yes.** Over the whole period the largest difference is 0.1, because published pay levels are rounded to the pound.
- PAYE RTI median pay, November 2026: published 4.4%, rebuilt 4.38%.

## Findings
**1. The possible error is bigger than the result it affects.** ONS real total pay growth (CPIH) was -0.1% in August to October 2026, the first negative since May 2023 (-1.1%). ONS puts the possible understatement of pay growth at around 0.2 points. In my rebuild, adding 0.2 moves real total pay from -0.08% to 0.11% on CPI, and from -0.21% to -0.02% on CPIH. Caveat: my CPIH figure is 0.1 below ONS's because of rounded pay levels.

**2. The gap between the two measures did widen in 2026, but to a level seen before.** PAYE mean pay growth minus AWE total pay growth averaged -0.40 in 2025 and 0.40 in January to October 2026. It was also 0.40 in 2017 and 0.50 in 2018. Range before 2026: -1.99 to 1.70. The choice of measure matters: median pay against AWE total did not widen at all (0.37 in both years), while median pay against AWE regular did (0.43 to 0.85).

**3. The obvious alarm rings, but it rings anyway.** Rule: more than 0.5 points from the previous 12-month average, three months running. It rang in August 2026, and nine times in the 112 months tested before 2026 (seven outside March 2020 to June 2022).

**4. Planted errors confirm it.** 12 versions, 103 start months each, alarm within 10 months: no error 24% on average (10% to 39%); 0.2 points 30% (10% to 47%); 0.5 points 40%; 1 point 61%; 2 points 88% (79.6% to 99%). Best version at 0.2: median pay against AWE regular pay, tolerance 0.5, 29% to 47%. **Do not quote only the main version (38% to 37%): it is the one most favourable to the argument.**

**5. The fault was larger upstream.** Register employment, January 2026 against December 2025: under-20 businesses +3.2%, larger -0.6%, 3.8 points apart, about 19 times the effect on pay growth. Caveat: ONS gives no normal-year comparison, so this does not prove a register check would have rung.

## What the data cannot tell you
- The true error: 0.2 points is preliminary and the assessment is not finished.
- Whether published pay figures will be revised.
- How much of the rise in small-business employment was genuine.
- What users saw at the time: this uses current figures, not the versions first published.
- Exact probabilities: start months overlap, so they are not independent.
- AWE covers Great Britain; PAYE RTI covers the UK.

## Sources
See `README.md`. ONS series: KAB9, KAI7, KAC3, KAI9, A3WW, D7BT, L522; PAYE RTI seasonally adjusted tables, sheets 2 and 3.

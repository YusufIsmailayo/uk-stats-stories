# Findings: ketamine among children in treatment, England

## Headline check
- Official (release summary): 16,181 children aged 17 and under in treatment in 2025 to 2026, 0.2% down from 16,212; 34% below the 2008 to 2009 peak of 24,494. Ketamine: 1,432 children, up from 512 in 2021 to 2022, "almost 3 times as many".
- Rebuilt (Table 5.3 totals): 16,181; 16,212; -0.2%; 33.9% below 24,494. Ketamine 1,432 and 512; 2.8 times.
- **Match: yes.** Official ketamine share is given as 9%; I compute 8.8% (8.849886), which the release rounds up. I use 8.8%.

## Findings

**1. Ketamine problems rose every year from 2021 to 2022 to 2024 to 2025, then fell for the first time since 2020 to 2021: 512, 719, 1,201, 1,465, 1,432.**
- Year-on-year change: +207, +482, +264, then -33 (-2.3%). Peak is 1,465 in 2024 to 2025. 2025 to 2026 is 2.8 times 2021 to 2022 (+179.7%) and 2.61 times the previous high before this run (549 in 2019 to 2020).
- Calculation: `num("Ketamine")` from Table 5.3 (any-citation), diffs and ratios in the F1 block of analysis.py.
- Caveat: the 33 fall is small and a single year; it may be noise. Ketamine counts also fell sharply earlier: 434 in 2013 to 2014, 243 in 2014 to 2015 and 128 in 2015 to 2016, before recovering, so history shows reversals.

**2. Ketamine rose much faster than the overall treatment population.**
- All children in treatment: 11,326 (2021 to 2022) to 16,181 (2025 to 2026), +42.9% (+4,855). Ketamine +920 of that, 18.9% of the rise. Ketamine share of children in treatment: 4.5% (4.52) to 8.8% (8.85); share was 9.0% in 2024 to 2025.
- The overall total has also stopped growing (16,212 to 16,181).
- Caveat: children can report several substances, so ketamine's +920 is not a separate group from the rest of the rise, and 18.9% is a share of net change, not a count of distinct new children.

**3. Against other substances, ketamine is the fastest-growing of the large groups and is now 4th most reported.**
- Change in children reporting, 2021 to 2022 to 2025 to 2026: cannabis +3,574 (+36.3%), nicotine +2,359 (+169.8%), alcohol +1,136 (+21.9%), ketamine +920 (+179.7%), solvents/inhalants +548 (+166.6%), psychoactive substances +471 (+636.5% from a small base of 74). Counts, 2021 to 2022 to 2025 to 2026: solvents/inhalants (includes nitrous oxide) 329 to 877; psychoactive substances 74 to 545; benzodiazepines 340 to 180 (-160, -47.1%); cocaine 937 to 901 (-36, -3.8%); amphetamine (not ecstasy) -50 (-50.0%).
- Ketamine rank by number: 6th in 2021 to 2022, 4th in 2025 to 2026 (cannabis 13,419; alcohol 6,315; nicotine 3,748; ketamine 1,432; ecstasy 1,041). It has passed cocaine (901, now 6th); ecstasy (1,041) stays 5th.
- Calculation: F3 block of analysis.py. Caveat: percentage change from small bases is volatile; nicotine is recorded alongside, not instead of, other substances.

**4. As a main (primary) problem, ketamine is still rising, even though any-citation fell.**
- Primary citations (Table 5.2): 103 (2021 to 2022), 176, 379, 559, 701 (2025 to 2026). In 2025 to 2026 primary ketamine is 701 children, 4.3% (4.33) of children in treatment, versus 1,432 any-citation.
- Inference: the mix may be shifting from ketamine as a secondary substance to ketamine as the main reason for treatment. The tables do not say why.
- Caveat: Table 5.2 is read directly in analysis.py (printed only for 2019 to 2020 onwards).

## What the data cannot tell you
- Why numbers rose: no causes are in these tables (use, availability, referral practice, recording).
- Prevalence: these are children who reached treatment, not all children who use ketamine.
- Whether the 2025 to 2026 dip is a turning point: one year.
- Substance counts overlap; they cannot be summed.
- Data are England only (NDTMS).
- Table 5.3 gives no breakdown of ketamine by age, sex or region in the trend.
- 2020 to 2021 and 2021 to 2022 both show 512 ketamine children; I checked against the table share (4.65% and 4.52% on different totals), so it is a coincidence of values, not a copy.

## Sources
- Release: https://www.gov.uk/government/statistics/substance-misuse-treatment-for-children-2025-to-2026
- Report (main points): https://www.gov.uk/government/statistics/substance-misuse-treatment-for-children-2025-to-2026/childrens-substance-misuse-treatment-2025-to-2026-report
- Data tables (ODS; Tables 1.3, 5.2, 5.3): https://assets.publishing.service.gov.uk/media/6b16dd26ae6f3e4b9fd52f76/childrens-substance-misuse-treatment-2025-to-2026-data-tables.ods

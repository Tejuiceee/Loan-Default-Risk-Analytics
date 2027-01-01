# Business Questions

This folder contains SQL queries used for primary business questions and supporting analysis. The type of each query is identified in its opening comments. Results and interpretation are documented in `documentation/business_analysis.md`.

| ID | Type | Question | SQL file |
|---|---|---|---|
| Q01 | Business question | Which loan purposes have higher observed default rates? | [Q01_default_rate_by_purpose.sql](Q01_default_rate_by_purpose.sql) |
| Q02 | Supporting analysis | How are loans distributed across annual income groups? | [Q02_income_band_distribution.sql](Q02_income_band_distribution.sql) |
| Q03 | Business question | Do lower-income borrowers default more often? | [Q03_default_rate_by_income.sql](Q03_default_rate_by_income.sql) |
| Q04 | Business question | Do 60-month loans have a higher observed default rate than 36-month loans? | [Q04_default_rate_by_term.sql](Q04_default_rate_by_term.sql) |
| Q05 | Business question | Do loans with higher interest rates have higher observed default rates? | [Q05_default_rate_by_interest_rate.sql](Q05_default_rate_by_interest_rate.sql) |
| Q06 | Business question | Does the income pattern from Q03 still appear within each loan term? | [Q06_income_and_term_segments.sql](Q06_income_and_term_segments.sql) |

New queries will be added in sequence. Supporting analyses provide context for the related business questions; they are not presented as standalone business findings.

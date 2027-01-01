# Business Analysis

This document records business questions investigated using the `loans_classified` view. The rates below describe observed outcomes among resolved loans; they do not establish causation.

## Q01. Which loan purposes have higher observed default rates?

**SQL query:** [Q01_default_rate_by_purpose.sql](../sql/business_questions/Q01_default_rate_by_purpose.sql)

### Method

For each loan purpose, the query counts all loans, counts loans with a resolved outcome, counts defaults, and calculates:

`Observed default rate = defaults / resolved loans × 100`

Unresolved loans (`default_flag IS NULL`) are excluded from the denominator. The overall benchmark is **19.98%**: 269,360 defaults among 1,348,099 resolved loans.

### Results

| Loan purpose | Total loans | Resolved loans | Defaults | Observed default rate |
|---|---:|---:|---:|---:|
| small_business | 24,689 | 15,577 | 4,652 | 29.86% |
| renewable_energy | 1,445 | 936 | 222 | 23.72% |
| moving | 15,403 | 9,526 | 2,229 | 23.40% |
| house | 14,136 | 7,298 | 1,599 | 21.91% |
| medical | 27,488 | 15,614 | 3,411 | 21.85% |
| debt_consolidation | 1,277,877 | 781,442 | 165,327 | 21.16% |
| other | 139,440 | 78,301 | 16,508 | 21.08% |
| educational | 424 | 423 | 88 | 20.80% |
| vacation | 15,525 | 9,084 | 1,744 | 19.20% |
| major_purchase | 50,445 | 29,550 | 5,498 | 18.61% |
| home_improvement | 150,457 | 87,721 | 15,576 | 17.76% |
| credit_card | 516,971 | 295,625 | 50,057 | 16.93% |
| car | 24,013 | 14,652 | 2,157 | 14.72% |
| wedding | 2,355 | 2,350 | 292 | 12.43% |

### Findings

- Small-business loans have the highest observed default rate at **29.86%**, which is 9.88 percentage points above the overall 19.98% benchmark. This rate is based on 15,577 resolved loans.
- Renewable-energy (23.72%) and moving (23.40%) are also above the overall benchmark.
- Wedding (12.43%), car (14.72%), and credit-card loans (16.93%) are below the overall benchmark.
- Debt consolidation has the largest number of defaults (165,327), but its observed default rate is 21.16%. This shows why comparing rates, rather than default counts alone, is important.

### Interpretation and limitations

These are differences in observed default rates, not evidence that loan purpose itself causes default. Borrower characteristics and loan terms may differ across purpose groups.

Smaller groups—particularly educational (423 resolved loans) and renewable energy (936)—have less data than large groups, so their rates should be interpreted cautiously. No statistical significance test has been performed at this stage.

The analysis includes only resolved loans. Current, late, and grace-period loans remain excluded because their final outcomes are not yet known. This can create selection bias, especially for more recent loans.

### Related question

The relationship between annual income and observed default rates is examined in Q03 below.

## Q03. Do lower-income borrowers default more often?

**SQL query:** [Q03_default_rate_by_income.sql](../sql/business_questions/Q03_default_rate_by_income.sql)

**Supporting analysis:** [Q02_income_band_distribution.sql](../sql/business_questions/Q02_income_band_distribution.sql) provides the loan and resolved-outcome counts used to assess the income bands.

### Method

Annual income is self-reported and expressed in USD. Loans with missing or zero annual income are excluded using `WHERE annual_inc > 0`. The six positive-income bands are compared using the observed default rate:

`Observed default rate = defaults / resolved loans × 100`

Only loans with a resolved outcome (`default_flag IS NOT NULL`) contribute to the denominator. The overall benchmark is **19.98%** across all 1,348,099 resolved loans. After excluding the 365 resolved loans with missing or zero income, the six valid bands contain 1,347,734 resolved loans and 269,292 defaults.

### Results

| Annual income band (USD) | Resolved loans | Defaults | Observed default rate |
|---|---:|---:|---:|
| Under $30k | 78,558 | 19,171 | 24.40% |
| $30k–$50k | 309,520 | 70,401 | 22.75% |
| $50k–$75k | 423,975 | 87,707 | 20.69% |
| $75k–$100k | 258,264 | 47,813 | 18.51% |
| $100k–$150k | 193,035 | 31,587 | 16.36% |
| $150k+ | 84,382 | 12,613 | 14.95% |

### Findings

- The observed default rate decreases at every successive income band, from **24.40%** for borrowers reporting under $30,000 to **14.95%** for those reporting $150,000 or more.
- The difference between the lowest- and highest-income bands is **9.45 percentage points**.
- The first three income bands are above the overall 19.98% benchmark; the upper three are below it.
- Each valid income band contains at least 78,558 resolved loans, so no income band has a very small resolved sample.

### Business interpretation

In this dataset, lower reported annual income is associated with a higher observed default rate. A credit team could consider income as one factor when deciding where additional manual review may be useful. Income alone should not be used to automatically reject applicants or determine creditworthiness.

### Limitations

This is an association, not proof that lower income causes default. Loan term, interest rate, loan purpose, and other borrower characteristics may vary across income bands and could explain some of the observed pattern. Further analysis would be needed to assess whether the income relationship remains after accounting for those factors.

The analysis uses only resolved loans. Current, late, and grace-period loans are excluded because their final outcomes are not yet known. The results describe loan records, not unique borrowers; a borrower may have more than one loan. Missing- and zero-income records are excluded from this income comparison.

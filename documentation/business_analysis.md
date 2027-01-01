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

### Next question

Investigate whether annual-income bands are associated with different observed default rates.

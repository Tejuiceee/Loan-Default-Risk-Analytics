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

## Q04. Do 60-month loans have a higher observed default rate than 36-month loans?

**SQL query:** [Q04_default_rate_by_term.sql](../sql/business_questions/Q04_default_rate_by_term.sql)

### Method

The query groups loans by repayment term (`36 months` or `60 months`). It counts all loans with `COUNT(*)`, counts loans with resolved outcomes using `COUNT(default_flag)`, counts defaults using `SUM(default_flag)`, and calculates the observed default rate:

`Observed default rate = defaults / resolved loans × 100`

Unresolved loans are excluded from the rate denominator because `COUNT(default_flag)` does not count `NULL` values.

### Results

| Loan term | Total loans | Resolved loans | Defaults | Observed default rate |
|---|---:|---:|---:|---:|
| 36 months | 1,609,754 | 1,023,206 | 163,926 | 16.02% |
| 60 months | 650,914 | 324,893 | 105,434 | 32.45% |
| **Total** | **2,260,668** | **1,348,099** | **269,360** | **19.98%** |

### Findings

- 60-month loans have a higher observed default rate (**32.45%**) than 36-month loans (**16.02%**), a difference of **16.43 percentage points**.
- The 60-month rate is approximately twice the 36-month rate.
- The share of loans with resolved outcomes is about **63.6%** for 36-month loans (1,023,206 of 1,609,754) and **49.9%** for 60-month loans (324,893 of 650,914).
- The 60-month group therefore has a lower resolution share, meaning a larger proportion of its loans remain unresolved and are excluded from the default-rate denominator.

### Business interpretation

In this dataset, 60-month loans are associated with a substantially higher observed default rate. Loan term may be a useful factor for further credit-risk investigation, but this comparison alone does not show that choosing a longer term causes default.

### Limitations and next analysis

The groups may differ in income, employment, interest rate, loan amount, purpose, and issue year. In addition, many 60-month loans may be newer and still have a `Current` status. Since only resolved loans are included in the rate calculation, different resolution shares can affect the comparison.

The next useful check is to compare 36- and 60-month loans within the same issue years. This can help investigate whether the term difference is partly explained by the mix of older and newer loans. It will not, by itself, establish causation.


## Q05. Do loans with higher interest rates have higher observed default rates?

**SQL query:** [Q05_default_rate_by_interest_rate.sql](../sql/business_questions/Q05_default_rate_by_interest_rate.sql)

### Method

The query uses `CASE WHEN` to group interest rates into seven bands. It then uses `GROUP BY rate_band` to calculate the number of total loans, resolved loans, defaults, and the observed default rate for each band.

`Observed default rate = defaults / resolved loans × 100`

Only resolved loans contribute to the denominator because `COUNT(default_flag)` ignores `NULL` values.

### Results

| Interest-rate band | Total loans (shown in output) | Resolved loans | Defaults | Observed default rate |
|---|---:|---:|---:|---:|
| Under 8% | 382,015 | 208,282 | 12,135 | 5.83% |
| 8%–11% | 457,345 | 264,867 | 32,061 | 12.10% |
| 11%–14% | 587,015 | 365,710 | 68,860 | 18.83% |
| 14%–17% | 409,356 | 244,837 | 61,372 | 25.07% |
| 17%–20% | 238,866 | 154,189 | 50,136 | 32.52% |
| 20%–25% | 136,909 | 83,879 | 32,205 | 38.39% |
| 25%+ | 49,072 | 26,335 | 12,591 | 47.81% |

### Findings

- The observed default rate increases at every successive interest-rate band, from **5.83%** below 8% to **47.81%** at 25% or above.
- The difference between the lowest and highest bands is **41.98 percentage points**. The highest rate is approximately 8.2 times the lowest rate.
- The 25%+ band has 26,335 resolved loans, so its result is not based on a tiny resolved sample.
- Across all bands, the displayed resolved-loan counts sum to **1,348,099**, and defaults sum to **269,360**, matching the dataset-wide resolved and default totals.

### Data check to revisit

The displayed `total_loans` counts across the seven bands sum to **2,260,578**, which is **90 fewer** than the known dataset total of 2,260,668. The band-level `total_loans` figures should be rechecked in MySQL Workbench before they are used as reconciled totals. The resolved-loan and default counts do reconcile, so the default-rate calculations shown above are based on matching denominators and numerators.

### Business interpretation

In this dataset, higher interest-rate bands are associated with higher observed default rates. One possible explanation is that the lender's risk-based pricing already assigned higher rates to borrowers it considered riskier. Interest rate should therefore be interpreted as an indicator associated with assessed risk, not as proof that a higher rate causes default.

### Limitations and next analysis

Interest rate may overlap with loan term, and borrower characteristics such as income and employment may also differ across interest-rate bands. Q04 showed a substantial difference in observed default rates by loan term, along with different resolution shares for 36- and 60-month loans.

A useful follow-up is to compare interest-rate bands separately within each loan term. This can help assess whether the interest-rate pattern is also present within 36-month and 60-month loans. The analysis still describes associations, not causal effects.


## Q06. Does the income pattern from Q03 still appear within each loan term?

**SQL query:** [Q06_income_and_term_segments.sql](../sql/business_questions/Q06_income_and_term_segments.sql)

### Method

This analysis combines the six positive annual-income bands used in Q03 with the two loan terms (36 and 60 months) examined in Q04. This produces 12 income-and-term segments.

Loans with missing or zero annual income are excluded using `WHERE annual_inc > 0`. For each segment, the query counts all loans, counts resolved loans, counts defaults, and calculates:

`Observed default rate = defaults / resolved loans × 100`

Only resolved loans contribute to the default-rate denominator because `COUNT(default_flag)` ignores `NULL` values. Results are ordered by income band and then loan term so the two terms can be compared within each income group.

### Results

| Annual income band (USD) | Loan term | Total loans | Resolved loans | Defaults | Observed default rate |
|---|---|---:|---:|---:|---:|
| Under $30k | 36 months | 119,326 | 73,550 | 17,068 | 23.21% |
| Under $30k | 60 months | 14,818 | 5,008 | 2,103 | 41.99% |
| $30k–$50k | 36 months | 390,822 | 253,140 | 47,929 | 18.93% |
| $30k–$50k | 60 months | 111,669 | 56,380 | 22,472 | 39.86% |
| $50k–$75k | 36 months | 486,836 | 314,143 | 49,884 | 15.88% |
| $50k–$75k | 60 months | 209,739 | 109,832 | 37,823 | 34.44% |
| $75k–$100k | 36 months | 286,039 | 183,362 | 25,308 | 13.80% |
| $75k–$100k | 60 months | 145,618 | 74,902 | 22,505 | 30.05% |
| $100k–$150k | 36 months | 219,021 | 136,590 | 16,462 | 12.05% |
| $100k–$150k | 60 months | 117,025 | 56,445 | 15,125 | 26.80% |
| $150k+ | 36 months | 106,731 | 62,196 | 7,240 | 11.64% |
| $150k+ | 60 months | 51,353 | 22,186 | 5,373 | 24.22% |
| **Total** | | **2,258,997** | **1,347,734** | **269,292** | |

### Validation

The 12 segments reconcile to **2,258,997 total loans**, **1,347,734 resolved loans**, and **269,292 defaults**. The resolved-loan and default totals match Q03 after excluding the 365 resolved loans with missing or zero annual income. The total loan count also matches the positive-income total from Q02.

### Findings

- The observed default rate decreases in every successive income band within both loan terms.
- For 36-month loans, the rate decreases from **23.21%** in the under-$30k group to **11.64%** in the $150k+ group, a difference of **11.57 percentage points**.
- For 60-month loans, the rate decreases from **41.99%** to **24.22%**, a difference of **17.77 percentage points**.
- Within every income band, the 60-month group has a higher observed default rate than the 36-month group.
- The difference between the 60-month and 36-month rates ranges from **12.58 to 20.93 percentage points** across the six income bands.

### Business interpretation

The decreasing income-related pattern observed in Q03 remains present when loans are compared separately within each term. This indicates that the Q03 pattern is not explained solely by the mix of 36- and 60-month loans.

The higher observed default rates for 60-month loans also remain visible within every income band. Income and term therefore provide useful dimensions for historical risk segmentation in this dataset.

### Limitations and next analysis

These are observed default rates among resolved loan records, not predicted default probabilities for new applicants. The analysis does not control for interest rate, employment length, loan purpose, loan amount, issue year, or other borrower characteristics. It does not establish that income or term causes default.

Resolution shares can differ across the segments, and unresolved loans are excluded from the rate calculations. The results should therefore be interpreted with the same maturity and selection-bias caution raised in Q04. A later analysis by issue year can help examine the effect of loan age and resolution patterns.

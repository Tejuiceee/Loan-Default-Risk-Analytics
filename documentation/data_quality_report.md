# Initial Data Quality Report

## Dataset overview

- Source: Lending Club accepted loans dataset, 2007–2018 Q4 (Kaggle).
- Original row count: 2,260,701.
- Original column count: 151.
- Selected fields for initial work: 10.
- Working-copy rows after excluding non-loan summary rows: 2,260,668.

## Record identification

The `id` field had no missing values in the original file. The inspection found no duplicate IDs among the regular loan records. There were 33 non-numeric ID values; inspection showed these rows contained summary/statistical descriptions rather than individual loans. Their `loan_status` values were missing.

Those 33 rows were excluded from the working copy. The original source file was not modified.

## Loan status distribution in the original source

| Loan status | Records |
|---|---:|
| Fully Paid | 1,076,751 |
| Current | 878,317 |
| Charged Off | 268,559 |
| Late (31–120 days) | 21,467 |
| In Grace Period | 8,436 |
| Late (16–30 days) | 4,349 |
| Does not meet credit policy: Fully Paid | 1,988 |
| Does not meet credit policy: Charged Off | 761 |
| Default | 40 |
| Missing | 33 |

## Missing values in the 10 selected fields

Counts below were calculated on the working copy after removing the 33 summary rows.

| Field | Missing values |
|---|---:|
| id | 0 |
| loan_amnt | 0 |
| term | 0 |
| int_rate | 0 |
| emp_length | 146,907 |
| annual_inc | 4 |
| issue_d | 0 |
| loan_status | 0 |
| purpose | 0 |
| addr_state | 0 |

Interpretation:
- `emp_length` has missing values (about 6.5% of working records). Retain these records and treat missing employment length explicitly during analysis.
- Only four records have missing `annual_inc`; exclude them only from income-specific calculations when required.
- Do not remove rows from the full working dataset solely because these fields are missing.

## Categorical checks

- `term`: 36 months = 1,609,754; 60 months = 650,914.
- `emp_length`: 12 observed labels plus missing values; missing count = 146,907.
- `purpose`: 14 observed categories.
- `addr_state`: 51 observed codes (50 states plus DC); no obvious unexpected categories were found.

## Numeric and date checks

| Field | Minimum | Maximum | Initial finding |
|---|---:|---:|---|
| loan_amnt | 500 | 40,000 | No zero or negative values |
| int_rate | 5.31 | 30.99 | No zero or negative values |
| annual_inc | 0 | 110,000,000 | 1,667 zero-income values; four missing values |

- `issue_d` spans June 2007 through December 2018.
- No invalid `issue_d` dates were detected in the initial check.
- Retain zero-income records in the working dataset; use appropriate handling for income-specific analysis.

## Scope and limitations

This report documents the initial data understanding stage only. It does not claim that every source column has been cleaned, nor does it define the final default target. Loan-status mapping and modelling decisions should be documented separately before any default-rate or predictive analysis.

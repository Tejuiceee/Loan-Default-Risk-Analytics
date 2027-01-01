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
| Missing summary rows | 33 |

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
- `emp_length` has 146,907 missing values (about 6.5% of working records). Retain these records and treat missing employment length explicitly (for example, as `Unknown`) during analysis.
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
- Retain zero-income records in the working dataset; exclude zero or missing income only from income-specific analysis.
- The maximum annual income is unusually high but was not confirmed to be erroneous. Keep it in the dataset and use income brackets rather than relying only on averages.

## MySQL import and data validation

The 10-column working CSV was imported into the `loan_risk.loans` table using `LOAD DATA LOCAL INFILE`.

- Imported rows: 2,260,668.
- Distinct loan IDs: 2,260,668.
- Key aggregate checks in MySQL matched the earlier Python results, including term counts, missing-value counts, numeric ranges, and distinct state and purpose counts.
- The `issue_d` field was checked for trailing carriage-return bytes using `HEX()`; none were found.

### Import truncation issue

During the initial import, the `loan_status` column was defined as `VARCHAR(50)`. One source status, `Does not meet the credit policy. Status:Charged Off`, requires 51 characters. As a result, 761 rows were stored with the final `f` missing.

The issue was identified when the expected and actual default classifications differed by 761 records. The column was widened to `VARCHAR(60)`, and the affected values were repaired in place by restoring the final `f`. MySQL reported 761 rows matched and 761 rows changed, with zero warnings for the repair statement.

The maximum observed text lengths after the repair were:

| Column | Maximum observed length | Column capacity |
|---|---:|---:|
| loan_status | 51 | 60 |
| purpose | 18 | 50 |
| emp_length | 9 | 20 |
| term | 9 | 20 |
| issue_d | 8 | 10 |

No other selected text column was at its defined length limit.

The table-creation script now uses `VARCHAR(60)` for `loan_status`. The separate repair script documents the one-time correction applied to the already-imported table. It should not be run on a fresh import using the corrected table definition.

## Default target definition

The `loans_classified` view assigns a `default_flag` based on the final observed loan status:

| Loan status group | Classification |
|---|---:|
| Fully Paid, including policy-related Fully Paid | 0 — Non-default |
| Charged Off, Default, including policy-related Charged Off | 1 — Default |
| Current, In Grace Period, and both Late categories | NULL — Unresolved |

The unresolved loans are excluded from the resolved-loan denominator because their final outcome is not yet observed.

Final classification counts:

| Classification | Records |
|---|---:|
| Non-default (0) | 1,078,739 |
| Default (1) | 269,360 |
| Unresolved (NULL) | 912,569 |
| Total | 2,260,668 |

Resolved loans total 1,348,099. The observed default rate among resolved loans is 19.98% (269,360 / 1,348,099).

This is an observed rate among loans with final outcomes, not a prediction of an individual borrower's probability of default. Excluding unresolved loans may introduce selection bias: late loans may later become charged off, and more recent loans are more likely to remain unresolved. Time-based comparisons should account for loan maturity.

## Scope and limitations

This report records the initial data understanding, import validation, and default-target definition. It does not claim that every one of the original 151 source columns has been cleaned. Business-segment analysis is being carried out separately using the `loans_classified` view.

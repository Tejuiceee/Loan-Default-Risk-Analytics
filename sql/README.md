# SQL Scripts

This folder contains the SQL queries used to create the project database, import the Lending Club working dataset, validate the data and answer business questions.

## Database setup and validation

The setup scripts are numbered in the order of the database workflow:

1. `01_create_database.sql` — create and select the `loan_risk` database.
2. `02_create_loans_table.sql` — create the `loans` table. The `loan_status` column is `VARCHAR(60)` to hold the longest source label.
3. `03_enable_local_infile.sql` — enable and verify local CSV loading.
4. `04_load_working_dataset.sql` — import `loans_working.csv`.
5. `05_validate_rows_and_ids.sql` — check the imported row count and distinct IDs.
6. `06_compare_with_python_checks.sql` — compare MySQL summary values with the earlier Python checks.
7. `07_validate_issue_dates.sql` — check the stored issue-date text and carriage-return bytes.
8. `08_loan_status_counts.sql` — inspect the loan-status distribution.
9. `09_fix_loan_status_truncation.sql` — document the one-time repair made to 761 statuses in the original imported table.
10. `10_create_loans_classified_view.sql` — create the view that labels resolved loans as default or non-default and leaves unresolved loans as NULL.

## Business questions

Queries for business analysis are stored separately in [`business_questions/`](business_questions/). Each query is named by question number and topic.

- [`Q01_default_rate_by_purpose.sql`](business_questions/Q01_default_rate_by_purpose.sql) — Which loan purposes have higher observed default rates?

The corresponding results and interpretation are recorded in [`documentation/business_analysis.md`](../documentation/business_analysis.md).

## Import notes

The Workbench connection was configured with `OPT_LOCAL_INFILE=1` under **Database → Manage Connections → Advanced → Others**. The server variable was then enabled and checked using `03_enable_local_infile.sql`.

Before running `04_load_working_dataset.sql`, replace the sample file path with the location of your own `loans_working.csv`. Run the import only when the `loans` table is empty.

## Validation summary

The imported table contains 2,260,668 rows and 2,260,668 distinct loan IDs. Key MySQL aggregate checks matched the earlier Python results.

During the original import, 761 values in `loan_status` were truncated because the column was initially defined as `VARCHAR(50)`, while the longest status requires 51 characters. The column was widened to `VARCHAR(60)` and those 761 values were repaired. The corrected table definition is in script 02; script 09 records the one-time repair for the existing imported table.

The `issue_d` column remains text for now. It will be converted to a date format before monthly or yearly trend analysis.

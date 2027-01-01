# SQL Scripts

These files contain the SQL used so far in the Loan Default Risk Analytics project.

## Execution order

1. `01_create_database.sql` — create and select the project database.
2. `02_create_loans_table.sql` — create the empty `loans` table.
3. `03_enable_local_infile.sql` — enable and verify local CSV loading.
4. `04_load_working_dataset.sql` — import `loans_working.csv`.
5. `05_validate_rows_and_ids.sql` — check the imported row count and unique IDs.
6. `06_compare_with_python_checks.sql` — compare MySQL summary values with the earlier Python results.
7. `07_validate_issue_dates.sql` — check the stored issue-date text and carriage-return bytes.
8. `08_loan_status_counts.sql` — show the loan-status distribution (start of Phase 4).

## Before importing the CSV

In MySQL Workbench, the connection's **Advanced → Others** setting was configured with:

```text
OPT_LOCAL_INFILE=1
```

After reconnecting, run `03_enable_local_infile.sql` to enable the server variable and confirm it is ON.

In `04_load_working_dataset.sql`, replace the sample path with the location of your own `loans_working.csv`.

**Important:** Run the import script only when the `loans` table is empty. Do not rerun it on an already-populated table, or you may get duplicate-primary-key errors.

## Notes

- The CSV header was verified as: `id,loan_status,annual_inc,purpose,emp_length,addr_state,loan_amnt,term,int_rate,issue_d`.
- The LOAD DATA column mapping follows that exact order.
- The Python and MySQL aggregate checks matched for the imported 2,260,668 rows.
- The issue-date HEX check found zero trailing carriage-return bytes. No date-cleanup UPDATE was needed.
- The failed experimental UPDATE statements are not included because the final check showed no cleanup was required.
- SQL explanations and detailed learning notes will be added during the SQL revision.

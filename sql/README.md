# SQL Scripts

This folder contains the SQL queries used for database creation, data import and validation of the Lending Club dataset.

## Scripts

The queries are arranged in the order they were used:

1. **Database Setup** – Created the `loan_risk` database.
2. **Table Creation** – Created the `loans` table with 10 columns and defined their data types.
3. **Data Import** – Imported the cleaned CSV using `LOAD DATA LOCAL INFILE`.
4. **Data Validation** – Checked record counts, unique IDs, missing values, numeric ranges and categorical values.
5. **Issue Date Check** – Verified the date field and checked for unwanted characters.
6. **Loan Status Analysis** – Prepared a status-wise distribution of loans.

## Validation Results

The imported dataset contains 2,260,668 records with 2,260,668 unique loan IDs.

The key validation results from MySQL matched the earlier Python analysis, confirming consistency between the two stages.

## Note

The `issue_d` column is currently stored as text. It will be converted into a date format when required for time-based analysis.

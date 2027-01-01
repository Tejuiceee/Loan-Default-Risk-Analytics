-- Phase 3, Step 3: Import the 10-column working CSV.
-- Replace the sample path below with the full path to your local file.
-- Run this only when loan_risk.loans is empty. Do not re-run on loaded data.

USE loan_risk;

LOAD DATA LOCAL INFILE 'C:/path/to/your/loans_working.csv'
INTO TABLE loans
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(id, loan_status, @inc, purpose, @emp, addr_state,
 loan_amnt, @term, int_rate, issue_d)
SET annual_inc = NULLIF(TRIM(@inc), ''),
    emp_length = NULLIF(TRIM(@emp), ''),
    term       = TRIM(@term);

SELECT COUNT(*) AS total_rows
FROM loans;

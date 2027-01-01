-- Phase 3, Step 4: Compare MySQL aggregates with the earlier Python checks.

USE loan_risk;

SELECT COUNT(*) AS total_rows,
       SUM(term = '36 months') AS term_36,
       SUM(term = '60 months') AS term_60,
       SUM(emp_length IS NULL) AS emp_null,
       SUM(annual_inc IS NULL) AS inc_null,
       SUM(annual_inc = 0) AS inc_zero,
       MIN(annual_inc) AS min_inc,
       MAX(annual_inc) AS max_inc,
       MIN(loan_amnt) AS min_amt,
       MAX(loan_amnt) AS max_amt,
       MIN(int_rate) AS min_rate,
       MAX(int_rate) AS max_rate,
       COUNT(DISTINCT addr_state) AS states,
       COUNT(DISTINCT purpose) AS purposes
FROM loans;

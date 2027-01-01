-- Create the resolved-loan default classification and add a proper issue date.
-- 1 = Default, 0 = Non-default, NULL = unresolved outcome.
-- issue_date uses the first day of the issue month because issue_d contains month and year only.

USE loan_risk;

CREATE OR REPLACE VIEW loans_classified AS
SELECT
    l.id,
    l.loan_status,
    l.annual_inc,
    l.purpose,
    l.emp_length,
    l.addr_state,
    l.loan_amnt,
    l.term,
    l.int_rate,
    l.issue_d,
    CASE
        WHEN l.loan_status = 'Default'          THEN 1
        WHEN l.loan_status LIKE '%Charged Off%' THEN 1
        WHEN l.loan_status LIKE '%Fully Paid%'  THEN 0
        ELSE NULL
    END AS default_flag,
    STR_TO_DATE(CONCAT('01-', l.issue_d), '%d-%b-%Y') AS issue_date
FROM loans l;

-- Verify the default classification counts after creating the view.
SELECT default_flag, COUNT(*) AS loans
FROM loans_classified
GROUP BY default_flag
ORDER BY default_flag;


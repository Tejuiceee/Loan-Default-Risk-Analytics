-- Create the resolved-loan default classification used in the analysis.
-- 1 = Default, 0 = Non-default, NULL = unresolved outcome.

USE loan_risk;

CREATE OR REPLACE VIEW loans_classified AS
SELECT l.*,
       CASE
           WHEN loan_status = 'Default'          THEN 1
           WHEN loan_status LIKE '%Charged Off%' THEN 1
           WHEN loan_status LIKE '%Fully Paid%'  THEN 0
           ELSE NULL
       END AS default_flag
FROM loans l;

SELECT default_flag, COUNT(*) AS loans
FROM loans_classified
GROUP BY default_flag
ORDER BY default_flag;

-- Phase 4, Step 1: Count loans in each repayment status.

USE loan_risk;

SELECT loan_status,
       COUNT(*) AS loans,
       ROUND(100 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS pct_of_all
FROM loans
GROUP BY loan_status
ORDER BY loans DESC;

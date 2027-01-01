-- Q02: How are loans distributed across annual income groups?
-- TYPE: SUPPORTING ANALYSIS
-- Purpose: Check the number of loan records and resolved outcomes in each income band
-- before comparing income-wise default rates.
-- Supports Q03: Does annual income have an association with loan default rates?
-- Income is self-reported and expressed in USD. Blank and zero income are grouped separately.

USE loan_risk;

SELECT CASE
           WHEN annual_inc IS NULL OR annual_inc <= 0 THEN '0. Excluded (blank/zero)'
           WHEN annual_inc < 30000  THEN '1. Under 30k'
           WHEN annual_inc < 50000  THEN '2. 30k-50k'
           WHEN annual_inc < 75000  THEN '3. 50k-75k'
           WHEN annual_inc < 100000 THEN '4. 75k-100k'
           WHEN annual_inc < 150000 THEN '5. 100k-150k'
           ELSE                          '6. 150k+'
       END AS income_band,
       COUNT(*)            AS total_loans,
       COUNT(default_flag) AS resolved_loans
FROM loans_classified
GROUP BY income_band
ORDER BY income_band;

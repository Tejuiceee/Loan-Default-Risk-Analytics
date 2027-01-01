-- Q06: Does the income pattern from Q03 still appear within each loan term?
-- Loans with missing or zero annual income are excluded, as in Q03.
-- Default rates use resolved loans only.

USE loan_risk;

SELECT CASE
           WHEN annual_inc < 30000  THEN '1. Under 30k'
           WHEN annual_inc < 50000  THEN '2. 30k-50k'
           WHEN annual_inc < 75000  THEN '3. 50k-75k'
           WHEN annual_inc < 100000 THEN '4. 75k-100k'
           WHEN annual_inc < 150000 THEN '5. 100k-150k'
           ELSE                          '6. 150k+'
       END AS income_band,
       term,
       COUNT(*)            AS total_loans,
       COUNT(default_flag) AS resolved_loans,
       SUM(default_flag)   AS defaults,
       ROUND(100 * SUM(default_flag) / COUNT(default_flag), 2)
                           AS default_rate_pct
FROM loans_classified
WHERE annual_inc > 0
GROUP BY income_band, term
ORDER BY income_band, term;

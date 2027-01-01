-- Q05: Do loans with higher interest rates have higher observed default rates?
-- Only resolved outcomes are included in the default-rate denominator.

USE loan_risk;

SELECT CASE
           WHEN int_rate < 8  THEN '1. Under 8%'
           WHEN int_rate < 11 THEN '2. 8%-11%'
           WHEN int_rate < 14 THEN '3. 11%-14%'
           WHEN int_rate < 17 THEN '4. 14%-17%'
           WHEN int_rate < 20 THEN '5. 17%-20%'
           WHEN int_rate < 25 THEN '6. 20%-25%'
           ELSE                    '7. 25%+'
       END AS rate_band,
       COUNT(*)            AS total_loans,
       COUNT(default_flag) AS resolved_loans,
       SUM(default_flag)   AS defaults,
       ROUND(100 * SUM(default_flag) / COUNT(default_flag), 2)
                           AS default_rate_pct
FROM loans_classified
GROUP BY rate_band
ORDER BY rate_band;

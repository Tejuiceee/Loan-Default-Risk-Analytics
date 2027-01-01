-- Q01: Which loan purposes have higher observed default rates?
-- Denominator includes only loans with a resolved outcome (default_flag is not NULL).

USE loan_risk;

SELECT purpose,
       COUNT(*)            AS total_loans,
       COUNT(default_flag) AS resolved_loans,
       SUM(default_flag)   AS defaults,
       ROUND(100 * SUM(default_flag) / COUNT(default_flag), 2)
                           AS default_rate_pct
FROM loans_classified
GROUP BY purpose
ORDER BY default_rate_pct DESC;

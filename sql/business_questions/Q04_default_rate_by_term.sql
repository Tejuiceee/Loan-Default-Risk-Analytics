-- Q04: Do 60-month loans have a higher observed default rate than 36-month loans?
-- Only loans with resolved outcomes (default_flag is not NULL) are included in the rate denominator.

USE loan_risk;

SELECT term,
       COUNT(*)            AS total_loans,
       COUNT(default_flag) AS resolved_loans,
       SUM(default_flag)   AS defaults,
       ROUND(100 * SUM(default_flag) / COUNT(default_flag), 2)
                           AS default_rate_pct
FROM loans_classified
GROUP BY term
ORDER BY term;

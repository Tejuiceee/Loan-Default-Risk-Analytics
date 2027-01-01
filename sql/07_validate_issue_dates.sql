-- Phase 3: Validate issue_d text values and check for trailing CR bytes.
-- The HEX check confirmed zero trailing carriage-return bytes.

USE loan_risk;

SELECT
    COUNT(*) AS total_rows,
    SUM(HEX(RIGHT(issue_d, 1)) = '0D') AS carriage_returns,
    MIN(CHAR_LENGTH(issue_d)) AS min_length,
    MAX(CHAR_LENGTH(issue_d)) AS max_length
FROM loans;

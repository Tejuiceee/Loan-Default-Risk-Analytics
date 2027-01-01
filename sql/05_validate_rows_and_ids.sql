-- Phase 3, Step 3: Confirm the import row count and unique IDs.

USE loan_risk;

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT id) AS unique_ids
FROM loans;

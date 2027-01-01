-- Repair the 761 loan_status values truncated during the original import.
-- This repair was applied to the existing loan_risk.loans table.
-- Do NOT run this on a fresh import where loan_status is already VARCHAR(60).

USE loan_risk;

ALTER TABLE loans
MODIFY COLUMN loan_status VARCHAR(60) NOT NULL;

UPDATE loans
SET loan_status = CONCAT(loan_status, 'f')
WHERE id > 0
  AND loan_status = 'Does not meet the credit policy. Status:Charged Of';

-- Expected for the original affected table: 761 rows changed.

-- Phase 3, Step 2: Create the empty loans table.
-- loan_status is VARCHAR(60) because the longest source label is 51 characters.

USE loan_risk;

CREATE TABLE loans (
    id           BIGINT UNSIGNED NOT NULL,
    loan_status  VARCHAR(60)     NOT NULL,
    annual_inc   DECIMAL(12,2)   NULL,
    purpose      VARCHAR(50)     NOT NULL,
    emp_length   VARCHAR(20)     NULL,
    addr_state   CHAR(2)         NOT NULL,
    loan_amnt    DECIMAL(10,2)   NOT NULL,
    term         VARCHAR(20)     NOT NULL,
    int_rate     DECIMAL(5,2)    NOT NULL,
    issue_d      VARCHAR(10)     NOT NULL,
    PRIMARY KEY (id)
);

DESCRIBE loans;

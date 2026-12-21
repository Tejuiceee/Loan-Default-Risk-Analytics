# Data Dictionary — Selected Fields

The project initially selected 10 fields from the 151-column Lending Club accepted loans dataset.

| Field | Description | Initial analysis use |
|---|---|---|
| `id` | Loan record identifier | Record identification and uniqueness checks |
| `loan_status` | Loan repayment/status outcome | Outcome segmentation |
| `annual_inc` | Borrower's reported annual income | Income profiling |
| `purpose` | Stated purpose of loan | Purpose-wise comparison |
| `emp_length` | Employment length | Employment profile |
| `addr_state` | Borrower's state code | Geographic segmentation |
| `loan_amnt` | Amount of loan | Loan size analysis |
| `term` | Loan duration (36 or 60 months in the inspected data) | Term-wise comparison |
| `int_rate` | Loan interest rate | Interest-rate analysis |
| `issue_d` | Month/year the loan was issued | Time-based analysis |

This is a working dictionary for the selected fields, not a complete dictionary for all 151 source columns.

# Loan Default Risk Analytics

An end-to-end analytics project using Python, SQL, and Power BI to explore Lending Club loan data and investigate patterns associated with loan repayment outcomes.

## Project status

**Completed so far:** initial dataset inspection, record-grain and ID checks, removal of 33 non-loan summary rows from the working copy, missing-value analysis, categorical checks, and numeric/date validation.

**Next stages:** SQL analysis and Power BI reporting. These will be added as the project progresses.

## Dataset

This project uses the Lending Club accepted loans dataset (2007–2018 Q4), obtained from Kaggle. The original CSV contains approximately 2.26 million records and 151 columns.

The raw dataset and generated working CSV are intentionally not stored in this repository. Download the dataset from its original Kaggle source and keep it locally.

## Local setup

1. Install Python and pandas:
   ```bash
   pip install pandas
   ```
2. Download and extract the Lending Club dataset.
3. Open the Python scripts in the `python/` folder.
4. Update the `RAW_FILE` path at the top of each script to point to your local CSV.
5. Run the scripts from the project folder in VS Code or a terminal.

The working-data creation script writes `loans_working.csv` in the project root. This file is ignored by Git.

## Repository structure

```text
Loan-Default-Risk-Analytics/
├── README.md
├── .gitignore
├── data/
│   └── README.md
├── python/
│   ├── 01_dataset_inspection.py
│   ├── 02_primary_key_check.py
│   ├── 03_missing_values.py
│   ├── 04_category_check.py
│   ├── 05_numeric_date_checks.py
│   └── 06_create_working_dataset.py
└── documentation/
    ├── data_dictionary.md
    └── data_quality_report.md
```

## Selected fields

The initial analysis focuses on these 10 columns:

| Column | Meaning |
|---|---|
| `id` | Loan record identifier |
| `loan_status` | Current repayment/loan outcome status |
| `annual_inc` | Borrower's reported annual income |
| `purpose` | Stated purpose of the loan |
| `emp_length` | Employment length |
| `addr_state` | Borrower's state code |
| `loan_amnt` | Loan amount |
| `term` | Loan term |
| `int_rate` | Interest rate |
| `issue_d` | Loan issue date |

## Important data handling notes

- The original source file is preserved unchanged.
- The 33 non-numeric ID rows were identified as summary/statistical rows rather than individual loan records and excluded only from the working copy.
- Missing employment length is retained for later treatment (for example, as an `Unknown` category).
- Four records have missing annual income; these can be excluded from income-specific analysis rather than removed from the complete working dataset.
- Zero annual income values are retained pending analysis-specific decisions.

## Disclaimer

This is an educational analytics project. Findings are exploratory and should not be used as a real-world credit decision system.

# Loan Default Risk Analytics

I'm working on this project to get practical experience with Python, SQL and Power BI by analysing Lending Club loan data. The idea is to understand what the dataset looks like, explore loan repayment patterns and see which factors may be related to a loan being charged off.

## Dataset

I’m using the Lending Club accepted loans dataset covering 2007 to 2018 Q4. The original file has around 2.26 million rows and 151 columns.

For the first stage, I selected 10 columns to work with:

- `id`
- `loan_status`
- `loan_amnt`
- `term`
- `int_rate`
- `annual_inc`
- `emp_length`
- `purpose`
- `addr_state`
- `issue_d`

The original dataset is large, so I’m keeping the CSV files on my computer instead of uploading them to GitHub.

## What I've done so far

- Checked the dataset structure and selected the columns needed for the initial analysis.
- Checked the loan IDs for missing values and duplicates.
- Found 33 rows that were summary rows rather than individual loan records. I left the original file untouched and excluded those rows from the working copy.
- Checked missing values in the selected columns.
- Looked at the values and counts in categorical columns such as `term`, `emp_length`, `purpose` and `addr_state`.
- Checked numeric ranges for loan amount, interest rate and annual income, and checked the issue dates.

A few observations from these checks:
- `emp_length` has 146,907 missing values.
- `annual_inc` has 4 missing values and 1,667 records with a value of zero.
- The loan issue dates in the data run from June 2007 to December 2018.

I'm keeping these records for now and will decide how to handle them when the relevant analysis is done.

## Project files

- `python/` — Python scripts used for the initial dataset checks and working-file creation.
- `documentation/` — notes on the selected columns and data quality findings.
- `data/` — instructions for storing the dataset locally.

## Running the scripts

1. Install pandas: `pip install pandas`
2. Download and extract the Lending Club dataset.
3. Open the scripts in the `python/` folder.
4. Update the `RAW_FILE` path in the scripts that read the original dataset.
5. Run the scripts in VS Code or from a terminal.

The working-data script creates `loans_working.csv` in the project folder. The CSV files are excluded from Git, so they will not be uploaded to this repository.

## What's next

The initial data checks are done. Next, I'll work on the SQL part, then build the analysis and visuals in Power BI. I'll update this README as the project moves forward.

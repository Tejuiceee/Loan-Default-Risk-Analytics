# Loan Default Risk Analytics

## About the project

This project analyses Lending Club loan data to understand borrower profiles, loan characteristics and repayment outcomes. The goal is to investigate factors associated with loan defaults and communicate findings through data analysis and visualization.

## Tools

- **Python and Pandas:** data inspection, preparation and quality checks
- **SQL:** database management, data validation and business analysis
- **Power BI:** dashboard development and visualization

## Dataset

The project uses the Lending Club Accepted Loans dataset (2007–2018 Q4), which contains approximately 2.26 million records and 151 source columns.

Ten fields were selected for the initial analysis. The raw dataset and generated working CSV are not included in this repository because of their size. See `data/README.md` for dataset instructions.

## Repository structure

- `python/` — Python scripts for dataset inspection and preparation
- `sql/` — database setup, import and validation scripts
- `sql/business_questions/` — SQL queries organised by business question
- `documentation/` — data dictionary, data quality report and business analysis results
- `data/` — instructions for obtaining and preparing the dataset

## Current progress

- Completed initial dataset inspection and data quality checks in Python.
- Created a 10-column working dataset with 2,260,668 records after excluding 33 non-loan summary rows.
- Created the `loan_risk` database and imported the working dataset into the `loans` table.
- Compared key MySQL aggregates with the earlier Python results.
- Corrected 761 truncated loan-status values caused by an initially undersized text column.
- Created the `loans_classified` view to distinguish defaults, non-defaults and unresolved loans.
- Completed the first business question: observed default rates by loan purpose.

See the files in `documentation/` for the detailed data-quality decisions and analysis results.

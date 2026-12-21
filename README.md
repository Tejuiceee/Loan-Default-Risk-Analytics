# Loan Default Risk Analytics

This project explores Lending Club loan data to understand repayment patterns and factors associated with charged-off loans.

**Tools:** Python (Pandas), SQL and Power BI.

## Dataset

Lending Club accepted loans, 2007–2018 Q4 (about 2.26 million rows and 151 columns). The original CSV is not included in this repository because of its size.

## Progress

So far, I have:
- Selected 10 columns for the initial analysis.
- Checked loan IDs and excluded 33 summary rows from the working copy.
- Checked missing values, categories, numeric ranges and issue dates.

The Python scripts are in `python/`; notes and data quality findings are in `documentation/`.

## Run locally

Install Pandas with `pip install pandas`, download the dataset, update the file path (`RAW_FILE`) in the relevant scripts, and run them in VS Code.

**Next:** SQL analysis, followed by Power BI dashboards.

"""Inspect the Lending Club CSV structure and selected sample fields."""

from pathlib import Path
import pandas as pd

# Update this path to the location of your extracted source CSV.
RAW_FILE = Path("accepted_2007_to_2018Q4.csv")

SELECTED_COLUMNS = [
    "id",
    "loan_status",
    "annual_inc",
    "purpose",
    "emp_length",
    "addr_state",
    "loan_amnt",
    "term",
    "int_rate",
    "issue_d",
]


def main() -> None:
    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {RAW_FILE.resolve()}\n"
            "Update RAW_FILE at the top of this script."
        )

    # Read only the header first; this avoids loading the 1.5 GB file into RAM.
    columns = pd.read_csv(RAW_FILE, nrows=0).columns.tolist()
    print(f"Total columns: {len(columns)}")
    print("\nFirst 20 columns:")
    print(columns[:20])

    missing_selected = [col for col in SELECTED_COLUMNS if col not in columns]
    if missing_selected:
        raise ValueError(f"Selected columns not found: {missing_selected}")

    sample = pd.read_csv(
        RAW_FILE,
        usecols=SELECTED_COLUMNS,
        nrows=5,
        low_memory=False,
    )
    print("\nSelected columns:")
    print(sample.columns.tolist())
    print("\nFirst five records:")
    print(sample.to_string(index=False))


if __name__ == "__main__":
    main()

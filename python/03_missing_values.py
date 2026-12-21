"""Calculate missing-value counts for the selected working-dataset fields."""

from pathlib import Path
import pandas as pd

WORKING_FILE = Path("loans_working.csv")
CHUNK_SIZE = 100_000
SELECTED_COLUMNS = [
    "id", "loan_amnt", "term", "int_rate", "emp_length",
    "annual_inc", "issue_d", "loan_status", "purpose", "addr_state",
]


def main() -> None:
    if not WORKING_FILE.exists():
        raise FileNotFoundError(
            f"Working dataset not found: {WORKING_FILE.resolve()}. "
            "Run 06_create_working_dataset.py first."
        )

    missing_counts = pd.Series(0, index=SELECTED_COLUMNS, dtype="int64")
    total_rows = 0

    for chunk in pd.read_csv(
        WORKING_FILE,
        usecols=SELECTED_COLUMNS,
        chunksize=CHUNK_SIZE,
        low_memory=False,
    ):
        total_rows += len(chunk)
        missing_counts = missing_counts.add(chunk.isna().sum(), fill_value=0)

    print(f"Total working-dataset rows: {total_rows:,}")
    print("\nMissing values by column:")
    print(missing_counts.astype("int64").to_string())


if __name__ == "__main__":
    main()

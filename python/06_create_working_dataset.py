"""Create a 10-column working CSV and exclude non-loan summary rows.

The original Lending Club CSV is never modified. Rows whose IDs are not
numeric are treated as non-loan summary rows and excluded from the output.
"""

from pathlib import Path
import pandas as pd

RAW_FILE = Path("accepted_2007_to_2018Q4.csv")
OUTPUT_FILE = Path("loans_working.csv")
CHUNK_SIZE = 100_000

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
            f"Dataset not found: {RAW_FILE.resolve()}. Update RAW_FILE in this script."
        )

    if OUTPUT_FILE.exists():
        OUTPUT_FILE.unlink()

    total_input_rows = 0
    total_saved_rows = 0

    for chunk in pd.read_csv(
        RAW_FILE,
        usecols=SELECTED_COLUMNS,
        dtype={"id": "string"},
        chunksize=CHUNK_SIZE,
        low_memory=False,
    ):
        total_input_rows += len(chunk)

        # Keep rows with numeric loan IDs; excludes the 33 summary rows found
        # during the initial source inspection.
        is_loan_record = chunk["id"].str.fullmatch(r"\d+", na=False)
        clean_chunk = chunk.loc[is_loan_record, SELECTED_COLUMNS]

        if not clean_chunk.empty:
            clean_chunk.to_csv(
                OUTPUT_FILE,
                mode="a",
                index=False,
                header=not OUTPUT_FILE.exists(),
            )
            total_saved_rows += len(clean_chunk)

        print(
            f"Processed {total_input_rows:,} rows; "
            f"saved {total_saved_rows:,} loan records."
        )

    print("\nWorking dataset created.")
    print(f"Input rows: {total_input_rows:,}")
    print(f"Rows saved: {total_saved_rows:,}")
    print(f"Output: {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    main()

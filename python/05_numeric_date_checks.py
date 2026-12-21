"""Check numeric ranges, non-positive values, missing values, and issue dates."""

from pathlib import Path
import pandas as pd

WORKING_FILE = Path("loans_working.csv")
CHUNK_SIZE = 100_000
NUMERIC_COLUMNS = ["loan_amnt", "int_rate", "annual_inc"]


def main() -> None:
    if not WORKING_FILE.exists():
        raise FileNotFoundError(
            f"Working dataset not found: {WORKING_FILE.resolve()}. "
            "Run 06_create_working_dataset.py first."
        )

    stats = {
        column: {"min": float("inf"), "max": float("-inf"),
                 "non_positive": 0, "missing": 0}
        for column in NUMERIC_COLUMNS
    }
    total_rows = 0
    invalid_issue_dates = 0
    earliest_issue_date = None
    latest_issue_date = None

    for chunk in pd.read_csv(
        WORKING_FILE,
        usecols=NUMERIC_COLUMNS + ["issue_d"],
        chunksize=CHUNK_SIZE,
        low_memory=False,
    ):
        total_rows += len(chunk)

        for column in NUMERIC_COLUMNS:
            values = pd.to_numeric(chunk[column], errors="coerce")
            stats[column]["missing"] += int(values.isna().sum())
            stats[column]["non_positive"] += int((values <= 0).sum())
            if values.notna().any():
                stats[column]["min"] = min(stats[column]["min"], float(values.min()))
                stats[column]["max"] = max(stats[column]["max"], float(values.max()))

        parsed_dates = pd.to_datetime(chunk["issue_d"], format="%b-%Y", errors="coerce")
        invalid_issue_dates += int(parsed_dates.isna().sum())
        chunk_min = parsed_dates.min()
        chunk_max = parsed_dates.max()

        if pd.notna(chunk_min):
            earliest_issue_date = (
                chunk_min if earliest_issue_date is None
                else min(earliest_issue_date, chunk_min)
            )
        if pd.notna(chunk_max):
            latest_issue_date = (
                chunk_max if latest_issue_date is None
                else max(latest_issue_date, chunk_max)
            )

    print(f"Rows checked: {total_rows:,}")
    print("\nNumeric checks:")
    for column, result in stats.items():
        print(
            f"{column}: min={result['min']}, max={result['max']}, "
            f"zero/negative={result['non_positive']:,}, "
            f"missing={result['missing']:,}"
        )

    print("\nIssue date checks:")
    print(f"Earliest valid issue date: {earliest_issue_date}")
    print(f"Latest valid issue date: {latest_issue_date}")
    print(f"Invalid/missing issue dates: {invalid_issue_dates:,}")


if __name__ == "__main__":
    main()

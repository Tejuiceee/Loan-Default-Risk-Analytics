"""Check missing IDs, duplicate IDs, and loan-status distribution by chunks."""

from pathlib import Path
from collections import Counter
import pandas as pd

RAW_FILE = Path("accepted_2007_to_2018Q4.csv")
CHUNK_SIZE = 100_000


def main() -> None:
    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {RAW_FILE.resolve()}. Update RAW_FILE in this script."
        )

    seen_ids: set[str] = set()
    duplicate_ids: set[str] = set()
    missing_id_count = 0
    non_numeric_id_count = 0
    status_counts: Counter = Counter()
    total_rows = 0

    for chunk in pd.read_csv(
        RAW_FILE,
        usecols=["id", "loan_status"],
        dtype={"id": "string", "loan_status": "string"},
        chunksize=CHUNK_SIZE,
    ):
        total_rows += len(chunk)
        missing_id_count += int(chunk["id"].isna().sum())
        non_numeric_mask = ~chunk["id"].str.fullmatch(r"\d+", na=False)
        non_numeric_id_count += int(non_numeric_mask.sum())
        status_counts.update(chunk["loan_status"].fillna("<MISSING>").tolist())

        for value in chunk.loc[~chunk["id"].isna(), "id"]:
            if value in seen_ids:
                duplicate_ids.add(value)
            else:
                seen_ids.add(value)

    print(f"Total records: {total_rows:,}")
    print(f"Missing IDs: {missing_id_count:,}")
    print(f"Non-numeric IDs: {non_numeric_id_count:,}")
    print(f"Unique IDs observed: {len(seen_ids):,}")
    print(f"Duplicate ID values: {len(duplicate_ids):,}")

    print("\nLoan status distribution:")
    for status, count in status_counts.most_common():
        print(f"{status}: {count:,}")


if __name__ == "__main__":
    main()

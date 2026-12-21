"""Inspect the distinct values and frequencies of categorical fields."""

from pathlib import Path
from collections import Counter
import pandas as pd

WORKING_FILE = Path("loans_working.csv")
CHUNK_SIZE = 100_000
CATEGORICAL_COLUMNS = ["term", "emp_length", "purpose", "addr_state"]


def main() -> None:
    if not WORKING_FILE.exists():
        raise FileNotFoundError(
            f"Working dataset not found: {WORKING_FILE.resolve()}. "
            "Run 06_create_working_dataset.py first."
        )

    counts = {column: Counter() for column in CATEGORICAL_COLUMNS}

    for chunk in pd.read_csv(
        WORKING_FILE,
        usecols=CATEGORICAL_COLUMNS,
        chunksize=CHUNK_SIZE,
        low_memory=False,
    ):
        for column in CATEGORICAL_COLUMNS:
            counts[column].update(chunk[column].fillna("<MISSING>").astype(str))

    for column, counter in counts.items():
        print(f"\n--- {column} ({len(counter)} distinct values) ---")
        for value, count in counter.most_common():
            print(f"{value}: {count:,}")


if __name__ == "__main__":
    main()

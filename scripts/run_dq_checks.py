"""Run a basic data quality profile against a CSV file."""

from __future__ import annotations

import argparse
from pathlib import Path

from data_quality import load_csv, profile_dataframe


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Load a CSV file and print a basic data quality profile."
    )
    parser.add_argument("csv_file", type=Path, help="Path to a CSV file.")
    return parser.parse_args()


def main() -> None:
    args = parse_arguments()
    data = load_csv(args.csv_file)
    profile = profile_dataframe(data)

    print(f"File: {args.csv_file}")
    print(f"Rows: {len(data):,}")
    print(f"Columns: {len(data.columns):,}")
    print("\nQuality profile:")
    print(profile.to_string(index=False))
    print("\nPreview:")
    print(data.head().to_string(index=False))


if __name__ == "__main__":
    main()

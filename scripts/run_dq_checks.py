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
    df = load_csv(args.csv_file)
    profile = profile_dataframe(df)

    print("\n----------------------------------")
    print("General information about the file:")
    print("----------------------------------")
    print(f"File: {args.csv_file}")
    print(f"\nRows: {len(df):,}")
    print(f"Columns: {len(df.columns):,}")
    print("\nQuality profile:")
    print(profile.to_string(index=False))
    # print("\nPreview:")
    # print(df.head().to_string(index=False))

    # show number of rows with null salary
    if "employees.csv" in str(args.csv_file) :
        print("\n------------------------------")
        print("Employee data quality checks:")
        print("------------------------------")

        # show number of rows with null salary
        count_null_salary = df['salary'].isnull().sum()
        print(f"\nNumber of rows with null salary: {count_null_salary}")

        # show number of rows with negative salary
        df_negative_salary = df[df['salary'] < 0]
        print(f"\nNumber of rows with negative salary: {len(df_negative_salary):,}\nPreview of negative salary records:")
        print(df_negative_salary.head().to_string(index=False))

        # identify and show number of bad/duplicate records
        bad_records = df[df.duplicated(subset='emp_id', keep=False)].sort_values(by='emp_id')
        print(f"\nNumber of bad/duplicate records: {len(bad_records):,}\nPreview of bad/duplicate records:")
        print(bad_records.head().to_string(index=False))

        # drop duplicates from the dataframe
        df_2 = df.drop_duplicates(subset='emp_id', keep='first')
        print(f"\nNumber of rows after dropping duplicates: {len(df_2):,}")

        # add a salary increment column by 8%
        df['new_salary'] = df['salary'] * 1.08
        print(f"\nNumber of rows with new salary: {len(df):,}\nPreview of new salary records:")
        print(df.head().to_string(index=False))

    


if __name__ == "__main__":
    main()

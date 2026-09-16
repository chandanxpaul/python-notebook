"""Run a basic data validation between two CSV files: source and target."""

from __future__ import annotations

import argparse
from pathlib import Path

from data_quality import load_csv, profile_dataframe


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Load the source and target CSV files and print basic data validation results."
    )
    parser.add_argument("src_file", type=Path, help="Path to the source CSV file.")
    parser.add_argument("tgt_file", type=Path, help="Path to the target CSV file.")
    return parser.parse_args()


def main() -> None:
    args = parse_arguments()
    src_df = load_csv(args.src_file)
    tgt_df = load_csv(args.tgt_file)
    src_profile = profile_dataframe(src_df)
    tgt_profile = profile_dataframe(tgt_df)

    print("\n-----------------------------------------")
    print("General information about the source file:")
    print("-----------------------------------------")
    print(f"File: {args.src_file}")
    print(f"\nRows: {len(src_df):,}")
    print(f"Columns: {len(src_df.columns):,}")
    print("\nQuality profile:")
    print(src_profile.to_string(index=False))
    # print("\nPreview source file:")
    # print(src_df.head().to_string(index=False))

    print("\n-----------------------------------------")
    print("General information about the target file:")
    print("-----------------------------------------")
    print(f"File: {args.tgt_file}")
    print(f"\nRows: {len(tgt_df):,}")
    print(f"Columns: {len(tgt_df.columns):,}")
    print("\nQuality profile:")
    print(tgt_profile.to_string(index=False))
    # print("\nPreview target file:")
    # print(tgt_df.head().to_string(index=False))

    # Missing IDs in target file (with set operations)
    missing_ids = set(src_df['transaction_id']) - set(tgt_df['transaction_id']) 
    missing_in_target = src_df[src_df['transaction_id'].isin(missing_ids)]
    print(f"\nNumber of missing IDs in target file (with set operations): {len(missing_in_target):,}")
    print(f"Preview of missing IDs in target file (with set operations):")
    print(missing_in_target.head().to_string(index=False))

    # Missing IDs in target file (with pandas merge operation)
    merged_df = src_df.merge(tgt_df, on='transaction_id', how='left', indicator=True, suffixes=('_src', '_tgt'))
    missing_in_target_pandas = merged_df[merged_df['_merge'] == 'left_only']
    print(f"\nNumber of missing IDs in target file (with merge operation): {len(missing_in_target_pandas):,}")
    print(f"Preview of missing IDs in target file (with merge operation):")
    print(missing_in_target_pandas.head().to_string(index=False))

    # Daily totals (aggregation of sales by date)
    daily_totals_src = src_df.groupby('sale_date')['amount'].sum().reset_index()
    daily_totals_src.columns = ['sale_date', 'total_amount']
    daily_totals_tgt = tgt_df.groupby('sale_date')['amount'].sum().reset_index()
    daily_totals_tgt.columns = ['sale_date', 'total_amount']
    # print(f"Source file aggregated:")
    # print(daily_totals_src.to_string(index=False))
    # print(f"Target file aggregated:")
    # print(daily_totals_tgt.to_string(index=False))
    df_aggregated = daily_totals_src.merge(daily_totals_tgt, on='sale_date', how='outer', suffixes=('_src', '_tgt'))
    df_aggregated['difference'] = df_aggregated['total_amount_src'] - df_aggregated['total_amount_tgt']
    print(f"\nDaily totals aggregated:")
    print(df_aggregated.to_string(index=False))

    # Product code clean up (strip whitespace)
    src_df['product_code_clean'] = src_df['product_code'].str.strip()
    print(f"\nProduct code clean (source):")
    print(src_df['product_code_clean'].head().to_string(index=False))



if __name__ == "__main__":
    main()

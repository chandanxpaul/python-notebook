"""Basic pandas data quality checks."""

from __future__ import annotations

import pandas as pd


def profile_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Return a simple per-column quality profile.

    The profile includes row counts, null counts/rates, distinct counts,
    and inferred dtypes. Use this as a starting point for deeper checks.
    """
    if df.empty:
        return pd.DataFrame(
            columns=[
                "column",
                "dtype",
                "row_count",
                "null_count",
                "null_rate",
                "distinct_count",
            ]
        )

    rows = len(df)
    profiles = []

    for column in df.columns:
        series = df[column]
        null_count = int(series.isna().sum())
        profiles.append(
            {
                "column": column,
                "dtype": str(series.dtype),
                "row_count": rows,
                "null_count": null_count,
                "null_rate": null_count / rows,
                "distinct_count": int(series.nunique(dropna=True)),
            }
        )

    return pd.DataFrame(profiles)

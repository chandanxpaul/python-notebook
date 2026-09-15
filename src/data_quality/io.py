"""CSV input helpers."""

from pathlib import Path

import pandas as pd


def load_csv(path: str | Path, **read_csv_kwargs) -> pd.DataFrame:
    """Load a CSV file into a DataFrame.

    Parameters
    ----------
    path:
        Path to a `.csv` file.
    **read_csv_kwargs:
        Extra keyword arguments forwarded to ``pandas.read_csv``.

    Returns
    -------
    pandas.DataFrame
        The CSV data, with fully blank rows removed.
    """
    csv_path = Path(path)

    if csv_path.suffix.lower() != ".csv":
        raise ValueError(
            f"Unsupported file type '{csv_path.suffix}'. Use a .csv file."
        )
    if not csv_path.is_file():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    return pd.read_csv(csv_path, **read_csv_kwargs).dropna(how="all")

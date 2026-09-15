from pathlib import Path

import pytest

from data_quality import load_csv


def test_load_csv_rejects_non_csv_file(tmp_path: Path) -> None:
    text_file = tmp_path / "prices.txt"
    text_file.write_text("date,close\n2026-01-01,100\n")

    with pytest.raises(ValueError, match="Unsupported file type"):
        load_csv(text_file)


def test_load_csv_removes_fully_blank_rows(tmp_path: Path) -> None:
    csv_file = tmp_path / "prices.csv"
    csv_file.write_text("date,close\n2026-01-01,100\n,\n")

    data = load_csv(csv_file)

    assert data.to_dict("records") == [{"date": "2026-01-01", "close": 100.0}]

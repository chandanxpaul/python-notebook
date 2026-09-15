import pandas as pd
import pytest

from data_quality import profile_dataframe


def test_profile_dataframe_reports_nulls_and_distinct_values() -> None:
    data = pd.DataFrame(
        {
            "id": [1, 2, 2],
            "name": ["alpha", None, "gamma"],
        }
    )

    profile = profile_dataframe(data).set_index("column")

    assert profile.loc["id", "null_count"] == 0
    assert profile.loc["id", "distinct_count"] == 2
    assert profile.loc["name", "null_count"] == 1
    assert profile.loc["name", "null_rate"] == pytest.approx(1 / 3)

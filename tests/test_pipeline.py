import pandas as pd
import pytest

from ctr_system.data.pipeline import quality_checks, time_split


def make_df(n=100):
    return pd.DataFrame({
        "hour": range(n),
        "click": [1 if i % 5 == 0 else 0 for i in range(n)],
        "site_id": ["a", "b"] * (n // 2),
    })


def test_quality_checks_ok():
    report = quality_checks(make_df())
    assert report.ok
    assert report.rows == 100
    assert report.click_rate == pytest.approx(0.2)


def test_quality_checks_missing_column():
    report = quality_checks(pd.DataFrame({"click": [0, 1]}))
    assert not report.ok


def test_time_split_is_chronological():
    train, val, test = time_split(make_df(100))
    assert len(train) == 70 and len(val) == 15 and len(test) == 15
    assert train["hour"].max() < val["hour"].min() < test["hour"].min()

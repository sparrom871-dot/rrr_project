"""營業額分析功能的單元測試"""

from io import StringIO

import pandas as pd
import pytest

from rrr_project.analysis import (
    load_data,
    descriptive_stats,
    trend_analysis,
    industry_comparison,
)


@pytest.fixture
def sample_data():
    """建立營業額已知的測試資料"""
    return pd.DataFrame({
        "industry_code": ["47"] * 24 + ["56"],
        "industry": ["零售業"] * 24 + ["餐飲業"],
        "date": list(pd.date_range(
            "2024-01-01", periods=24, freq="MS"
        )) + [pd.Timestamp("2025-12-01")],
        "revenue": [100.0] * 12 + [120.0] * 12 + [50.0]
    })


def test_load_data():
    """測試日期轉換與金額單位轉換"""
    csv = StringIO(
        "行業代碼,行業別,資料期(民國年),統計值(金額)\n"
        "47,零售業,11401,10000000\n"
    )

    df = load_data(csv)

    assert len(df) == 1
    assert df.iloc[0]["date"] == pd.Timestamp("2025-01-01")
    assert df.iloc[0]["revenue"] == pytest.approx(100.0)


def test_descriptive_stats(sample_data):
    """測試敘述統計結果"""
    result = descriptive_stats(sample_data, "零售業")

    assert result["count"] == 24
    assert result["mean"] == pytest.approx(110.0)
    assert result["min"] == 100.0
    assert result["max"] == 120.0
    assert result["50%"] == 110.0


def test_trend_analysis(sample_data):
    """測試移動平均與年成長率"""
    result = trend_analysis(sample_data, "零售業")

    assert len(result) == 24
    assert result.iloc[-1]["ma12"] == pytest.approx(120.0)
    assert result.iloc[-1]["yoy"] == pytest.approx(20.0)


def test_industry_comparison(sample_data):
    """測試行業篩選及營業額排序"""
    result = industry_comparison(
        sample_data,
        "2025-12",
        ["零售業", "餐飲業"]
    )

    assert len(result) == 2
    assert result.iloc[0]["industry"] == "零售業"
    assert result.iloc[0]["revenue"] == 120.0
    assert result.iloc[1]["revenue"] == 50.0
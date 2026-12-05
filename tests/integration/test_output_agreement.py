"""驗證分析結果的一致性及浮點數容許誤差。"""

from pathlib import Path

import pytest

from rrr_project.analysis import analyze_csv

SAMPLE = Path(__file__).resolve().parents[2] / "data" / "sample.csv"

ATOL = 1e-9
RTOL = 1e-9

DERIVED_FIELDS = {"mean", "std", "25%", "50%", "75%", "ma12", "yoy"}


def assert_outputs_agree(actual, expected, path=()):
    """遞迴比較完整輸出，不忽略欄位或缺失值。"""

    # 資料型態必須一致
    assert type(actual) is type(expected), f"Type mismatch: {path}"

    if isinstance(expected, dict):
        # 檢查欄位及順序
        assert list(actual) == list(expected), f"Keys mismatch: {path}"

        for key in expected:
            assert_outputs_agree(actual[key], expected[key], path + (key,))

    elif isinstance(expected, list):
        # 檢查筆數及排列順序
        assert len(actual) == len(expected), f"Length mismatch: {path}"

        for i, (a, b) in enumerate(zip(actual, expected)):
            assert_outputs_agree(a, b, path + (i,))

    elif isinstance(expected, float) and path and path[-1] in DERIVED_FIELDS:
        # 衍生統計量允許浮點數誤差
        assert actual == pytest.approx(
            expected, abs=ATOL, rel=RTOL
        ), f"Numeric mismatch: {path}"

    else:
        # 其他數值、文字、日期及缺失值須完全相同
        assert actual == expected, f"Value mismatch: {path}"


def test_repeatability():
    """相同 CSV 重複分析，輸出應一致。"""
    first = analyze_csv(SAMPLE)
    second = analyze_csv(SAMPLE)

    assert_outputs_agree(second, first)


def test_derived_tolerance():
    """衍生統計量允許微小浮點數誤差。"""
    assert_outputs_agree(
        {"mean": 1.0 + 1e-10},
        {"mean": 1.0},
    )


@pytest.mark.parametrize(
    "actual, expected",
    [
        ({"revenue": 1.0 + 1e-10}, {"revenue": 1.0}),
        ({"mean": 1.01}, {"mean": 1.0}),
        ({"count": 2}, {"count": 1}),
        ({"count": 1.0}, {"count": 1}),
        ({"ma12": 0.0}, {"ma12": None}),
        (["A", "B"], ["B", "A"]),
        ({"mean": 1.0}, {"mean": 1.0, "std": 0.0}),
    ],
)
def test_reject_mismatch(actual, expected):
    """確認不合法的輸出差異會被拒絕。"""
    with pytest.raises(AssertionError):
        assert_outputs_agree(actual, expected)

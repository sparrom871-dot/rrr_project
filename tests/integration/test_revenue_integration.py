"""營業額分析整合測試"""

import csv
import json
from pathlib import Path

import pytest
from click.testing import CliRunner
from fastapi.testclient import TestClient

from rrr_project.analysis import analyze_csv
from rrr_project.api import app
from rrr_project.scripts.rrr_project_script import rrr_project_cli

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
SAMPLE = DATA_DIR / "sample.csv"
BAD = DATA_DIR / "bad.csv"

client = TestClient(app)


def test_analyze_csv():
    """驗證真實 CSV 的分析結果"""
    result = analyze_csv(SAMPLE)

    assert len(result["results"]) > 0
    assert len(result["comparisons"]) > 0

    # 獨立計算原始資料平均數
    with SAMPLE.open(encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))

    for item in result["results"]:
        values = [
            float(row["統計值(金額)"]) / 100000
            for row in rows
            if row["行業別"] == item["industry"]
        ]

        assert item["statistics"]["mean"] == pytest.approx(sum(values) / len(values))


def test_invalid_csv():
    """確認錯誤資料會觸發 ValueError"""
    with pytest.raises(ValueError):
        analyze_csv(BAD)


def test_health():
    """確認 API 健康狀態"""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict():
    """確認 API 與分析函數結果一致"""
    with SAMPLE.open("rb") as file:
        response = client.post(
            "/predict",
            files={"file": ("sample.csv", file, "text/csv")},
        )

    assert response.status_code == 200
    assert response.json() == analyze_csv(SAMPLE)


def test_predict_invalid():
    """確認 API 拒絕錯誤資料"""
    with BAD.open("rb") as file:
        response = client.post(
            "/predict",
            files={"file": ("bad.csv", file, "text/csv")},
        )

    assert response.status_code == 422


def test_cli():
    """確認 CLI 與分析函數結果一致"""
    runner = CliRunner()
    result = runner.invoke(
        rrr_project_cli,
        ["--input", str(SAMPLE)],
    )

    assert result.exit_code == 0
    assert json.loads(result.output) == analyze_csv(SAMPLE)

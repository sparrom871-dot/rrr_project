"""台灣批發、零售及餐飲業營業額分析"""

import json

import numpy as np
import pandas as pd


def load_data(file):
    """讀取 CSV、驗證輸入及轉換資料"""
    df = pd.read_csv(file, dtype={"行業代碼": str})

    # 檢查必要欄位
    columns = {
        "行業代碼": "industry_code",
        "行業別": "industry",
        "資料期(民國年)": "period",
        "統計值(金額)": "revenue",
    }

    missing = set(columns) - set(df.columns)

    if missing:
        raise ValueError(f"缺少必要欄位：{sorted(missing)}")

    if df.empty:
        raise ValueError("CSV 沒有資料")

    df = df.rename(columns=columns)

    # 檢查缺失值
    if df[list(columns.values())].isna().any().any():
        raise ValueError("必要欄位含有缺失值")

    # 檢查日期格式
    period = pd.to_numeric(df["period"], errors="coerce")

    if not np.isfinite(period).all() or (period % 1 != 0).any():
        raise ValueError("資料期必須為民國年月整數")

    period = period.astype(int)

    if not (period % 100).between(1, 12).all():
        raise ValueError("月份必須介於 1 至 12")

    # 民國年月轉換為西元日期
    df["date"] = pd.to_datetime(
        {
            "year": period // 100 + 1911,
            "month": period % 100,
            "day": 1,
        }
    )

    # 檢查營業額是否合法
    revenue = pd.to_numeric(df["revenue"], errors="coerce")

    if not np.isfinite(revenue).all() or (revenue < 0).any():
        raise ValueError("營業額必須為非負數值")

    # 千元轉換為億元
    df["revenue"] = revenue / 100000

    if df.duplicated(["industry", "date"]).any():
        raise ValueError("同一行業及月份存在重複資料")

    return (
        df[["industry_code", "industry", "date", "revenue"]]
        .sort_values(["industry", "date"])
        .reset_index(drop=True)
    )


def descriptive_stats(df, industry):
    """計算指定行業的敘述統計量"""
    values = df.loc[df["industry"] == industry, "revenue"]

    return values.describe()


def trend_analysis(df, industry):
    """計算月營業額、移動平均及年成長率"""
    trend = df.loc[df["industry"] == industry, ["date", "revenue"]].sort_values("date")

    # 建立每月時間序列
    trend = trend.set_index("date").asfreq("MS")

    # 12 個月移動平均
    trend["ma12"] = trend["revenue"].rolling(12).mean()

    # 與去年同月相比的成長率（%）
    trend["yoy"] = (trend["revenue"] / trend["revenue"].shift(12) - 1) * 100

    return trend.reset_index()


def industry_comparison(df, month, industries):
    """比較指定月份的不同行業營業額"""
    date = pd.Period(month, freq="M").to_timestamp()

    # 篩選月份及指定行業
    result = df.loc[
        (df["date"] == date) & df["industry"].isin(industries), ["industry", "revenue"]
    ]

    # 依營業額由高至低排列
    return result.sort_values("revenue", ascending=False).reset_index(drop=True)


def analyze_csv(file):
    """執行完整的營業額分析"""
    df = load_data(file)
    industries = sorted(df["industry"].unique())
    results = []

    # 各行業的敘述統計及時間趨勢
    for industry in industries:
        stats = descriptive_stats(df, industry)
        trend = trend_analysis(df, industry)

        results.append(
            {
                "industry": industry,
                "statistics": json.loads(stats.to_json()),
                "trend": json.loads(trend.to_json(orient="records", date_format="iso")),
            }
        )

    # 各月份的行業營業額比較
    comparisons = {}

    for month in sorted(df["date"].dt.strftime("%Y-%m").unique()):
        comparison = industry_comparison(df, month, industries)

        comparisons[month] = json.loads(comparison.to_json(orient="records"))

    return {
        "results": results,
        "comparisons": comparisons,
    }

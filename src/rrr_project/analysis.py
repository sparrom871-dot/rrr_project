"""台灣批發、零售及餐飲業營業額分析"""

import pandas as pd


def load_data(file):
    """讀取 CSV 並進行資料前處理"""
    df = pd.read_csv(file, dtype={"行業代碼": str})

    # 將中文欄位重新命名
    df = df.rename(columns={
        "行業代碼": "industry_code",
        "行業別": "industry",
        "資料期(民國年)": "period",
        "統計值(金額)": "revenue"
    })

    # 民國年月轉換為西元日期
    period = df["period"].astype(int)
    df["date"] = pd.to_datetime({
        "year": period // 100 + 1911,
        "month": period % 100,
        "day": 1
    })

    # 營業額單位由千元轉換為億元
    df["revenue"] = pd.to_numeric(df["revenue"]) / 100000

    return df[
        ["industry_code", "industry", "date", "revenue"]
    ].sort_values(["industry", "date"]).reset_index(drop=True)


def descriptive_stats(df, industry):
    """計算指定行業的敘述統計量"""
    values = df.loc[df["industry"] == industry, "revenue"]

    return values.describe()


def trend_analysis(df, industry):
    """計算月營業額、移動平均及年成長率"""
    trend = df.loc[
        df["industry"] == industry, ["date", "revenue"]
    ].sort_values("date")

    # 建立每月時間序列
    trend = trend.set_index("date").asfreq("MS")

    # 12 個月移動平均
    trend["ma12"] = trend["revenue"].rolling(12).mean()

    # 與去年同月相比的成長率（%）
    trend["yoy"] = (
        trend["revenue"] / trend["revenue"].shift(12) - 1
    ) * 100

    return trend.reset_index()


def industry_comparison(df, month, industries):
    """比較指定月份的不同行業營業額"""
    date = pd.Period(month, freq="M").to_timestamp()

    # 篩選月份及指定行業
    result = df.loc[
        (df["date"] == date)
        & df["industry"].isin(industries),
        ["industry", "revenue"]
    ]

    # 依營業額由高至低排列
    return result.sort_values(
        "revenue", ascending=False
    ).reset_index(drop=True)
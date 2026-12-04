"""台灣產業營業額分析 API"""

import json

from fastapi import FastAPI, File, HTTPException, UploadFile

from .analysis import descriptive_stats, load_data, trend_analysis

app = FastAPI(title="Taiwan Business Revenue API")


@app.get("/health")
def health():
    """確認 API 運作狀態"""
    return {"status": "ok"}


@app.post("/predict")
def predict(file: UploadFile = File(...)):
    """接收 CSV 並回傳統計分析結果"""
    try:
        df = load_data(file.file)

        if df.empty:
            raise ValueError("CSV 沒有資料")

    except (ValueError, KeyError, TypeError) as error:
        raise HTTPException(status_code=422, detail=str(error)) from error

    # 計算各行業的敘述統計及時間趨勢
    results = []

    for industry in sorted(df["industry"].unique()):
        stats = descriptive_stats(df, industry)
        trend = trend_analysis(df, industry)

        results.append(
            {
                "industry": industry,
                "statistics": json.loads(stats.to_json()),
                "trend": json.loads(trend.to_json(orient="records", date_format="iso")),
            }
        )

    return {"results": results}

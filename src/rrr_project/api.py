"""台灣產業營業額分析 API"""

from fastapi import FastAPI, File, HTTPException, UploadFile

from .analysis import analyze_csv

app = FastAPI(title="Taiwan Business Revenue API")


@app.get("/health")
def health():
    """確認 API 運作狀態"""
    return {"status": "ok"}


@app.post("/predict")
def predict(file: UploadFile = File(...)):
    """接收 CSV 並回傳分析結果"""
    try:
        return analyze_csv(file.file)

    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error

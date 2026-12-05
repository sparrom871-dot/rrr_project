# Taiwan Industry Revenue Analysis

台灣批發、零售及餐飲業營業額分析系統。

本專案使用 Python 進行統計分析，透過 FastAPI 提供 API，並使用 Streamlit 建立互動式 Dashboard。前後端分別封裝於 Docker Container，透過 Docker Compose 整合。

## 1. Team Members

| Name | GitHub Username |
|---|---|
| 張耀騰 | sparrom871-dot |

## 2. Data Source

- 資料名稱：批發、零售及餐飲業營業額
- 提供機關：經濟部
- 資料來源：https://data.gov.tw/dataset/6842
- 授權方式：政府資料開放授權條款－第 1 版
- 資料格式：CSV
- 原始營業額單位：千元

## 3. Research Question and Real-world Application

本專案探討台灣批發、零售及餐飲業的營業額分布、時間變化及行業間差異。

產業分析人員及企業經營者可以利用本系統觀察市場發展趨勢、比較不同行業的營業額表現，作為市場研究與營運規劃的參考。

## 4. Input Data

必要欄位如下：

| Column | Description |
|---|---|
| 行業代碼 | 行業識別代碼 |
| 行業別 | 行業名稱 |
| 資料期(民國年) | 民國年月 |
| 統計值(金額) | 營業額，單位為千元 |

完整資料包含統計項目及計量單位欄位。

### Input Validation

- 必要欄位不得缺少。
- 必要欄位不得包含缺失值。
- CSV 不得為空。
- 資料期必須為合法年月。
- 營業額必須為有限且非負的數值。
- 相同行業及月份不得有重複紀錄。

不合法資料會觸發 ValueError，API 回傳 HTTP 422。

## 5. Statistical Analysis

### Descriptive Statistics

- 資料筆數
- 平均數
- 標準差
- 最小值與最大值
- 第一、第二及第三四分位數

### Time Trend Analysis

- 月營業額
- 12 個月移動平均
- 年成長率（YoY）

### Industry Comparison

依指定月份比較各行業營業額，並按營業額由高至低排列。

所有營業額統一轉換為億元，年成長率以百分比表示。

## 6. System Architecture

```text
CSV File
   |
Streamlit Frontend
   |
FastAPI Backend
   |
Python Processing Package
   |
JSON Results
   |
Dashboard
```

CLI 和 FastAPI 均呼叫 analysis.py 中的 analyze_csv() 函數，確保統計分析邏輯一致。

## 7. Local Installation

```bash
git clone https://github.com/sparrom871-dot/rrr_project.git
cd rrr_project

python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[test,dev]"
```

## 8. Command Line Interface

```bash
rrr_project --input data/sample.csv
```

將輸出保存為 JSON：

```bash
rrr_project --input data/sample.csv > result.json
```

## 9. FastAPI

啟動 API：

```bash
uvicorn rrr_project.api:app --port 8000
```

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | API 健康檢查 |
| POST | /predict | 上傳 CSV 並執行統計分析 |

Swagger UI：

http://127.0.0.1:8000/docs

## 10. Docker

### Build

```bash
docker build -t rrr_project:dev .
```

### Pull and Run Release

```bash
docker pull sparrom871/rrr_project:0.2.1

docker run --rm \
    -v "$PWD/data:/data:ro" \
    sparrom871/rrr_project:0.2.1 \
    --input /data/sample.csv
```

## 11. Docker Compose

```bash
docker compose up --build
```

| Service | Version | Address |
|---|---|---|
| Backend | v0.2.1 | http://localhost:8000 |
| Frontend | v0.1.1 | http://localhost:8501 |

Frontend 透過 Docker Network 使用 BACKEND_URL=http://backend:8000 呼叫後端 API。

確認服務狀態：

```bash
docker compose ps
```

停止服務：

```bash
docker compose down
```

## 12. Configuration

- `.env.example`：公開環境設定範例。
- `.env`：本機環境設定，不提交至 GitHub。
- `.venv`：Python 虛擬環境，不提交至 GitHub。
- GitHub Secrets：保存 Docker Hub 認證資訊。

本機前端使用 http://127.0.0.1:8000，容器內前端使用 http://backend:8000。

## 13. Testing

```bash
pytest
```

完整格式、程式品質及功能測試：

```bash
make test-all
```

測試包含：

- Unit Tests
- Integration Tests
- Input Validation
- API Tests
- CLI Tests
- Output Agreement Tests

## 14. CI/CD

GitHub Actions 在 Push 和 Pull Request 時執行測試及程式品質檢查。

推送版本 Tag 時，自動建立、測試並發布 Docker Image 至 Docker Hub。

- [Backend GitHub Actions](https://github.com/sparrom871-dot/rrr_project/actions)
- [Backend v0.2.1 Release Tag](https://github.com/sparrom871-dot/rrr_project/tree/v0.2.1)
- [Backend Docker Release CI](https://github.com/sparrom871-dot/rrr_project/actions/runs/47488846493)
- [Frontend Docker Release CI](https://github.com/sparrom871-dot/rrr_project_frontend/actions/runs/47497934395)


- [Tested Commit](https://github.com/sparrom871-dot/rrr_project/commit/ab8ea02702bfef3427aaa57e82cdc311b6a0dd60)
- [Final CI - All Tests Passed](https://github.com/sparrom871-dot/rrr_project/actions/runs/47500271570)
- [Final Project PR #6](https://github.com/sparrom871-dot/rrr_project/pull/6)



## 15. Repeatability and Replicability

使用相同的 sample.csv 和分析程式進行比較。

### Repeatability

```bash
rrr_project --input data/sample.csv > evidence/local_run1.json
rrr_project --input data/sample.csv > evidence/local_run2.json

diff -s evidence/local_run1.json evidence/local_run2.json
```

結果：兩次本機輸出完全一致。

### Replicability

```bash
docker run --rm \
    -v "$PWD/data:/data:ro" \
    sparrom871/rrr_project:0.2.1 \
    --input /data/sample.csv > evidence/docker_run.json

diff -s evidence/local_run1.json evidence/docker_run.json
```

結果：本機與 Docker 輸出完全一致。

### Agreement Rules

- 原始數值、日期、名稱、筆數、結構、型態、順序及缺失值必須完全相同。
- 衍生統計量的絕對及相對容許誤差皆設定為 1e-9。
- 第一次本機輸出作為參考結果。
- 不得透過四捨五入或刪除欄位掩蓋差異。

比較規則定義於 [test_output_agreement.py](tests/integration/test_output_agreement.py)。

### Evidence

| Evidence | File |
|---|---|
| Local Environment | [local_environment.txt](evidence/local_environment.txt) |
| Docker Environment | [docker_environment.json](evidence/docker_environment.json) |
| Code Comparison | [code_comparison.txt](evidence/code_comparison.txt) |
| Local Run 1 | [local_run1.json](evidence/local_run1.json) |
| Local Run 2 | [local_run2.json](evidence/local_run2.json) |
| Docker Run | [docker_run.json](evidence/docker_run.json) |
| Repeatability | [repeatability.txt](evidence/repeatability.txt) |
| Replicability | [replicability.txt](evidence/replicability.txt) |

## 16. Collaboration

- [Backend Pull Requests](https://github.com/sparrom871-dot/rrr_project/pulls?q=is%3Apr)
- [Frontend Pull Requests](https://github.com/sparrom871-dot/rrr_project_frontend/pulls?q=is%3Apr)
- [Reflection and Application Plan](REFLECTION.md)

## 17. Repository Links

| Repository | Link |
|---|---|
| Backend GitHub | https://github.com/sparrom871-dot/rrr_project |
| Frontend GitHub | https://github.com/sparrom871-dot/rrr_project_frontend |
| Backend Docker Hub | https://hub.docker.com/r/sparrom871/rrr_project |
| Frontend Docker Hub | https://hub.docker.com/r/sparrom871/rrr_project_frontend |
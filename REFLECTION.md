# Reflection and Application Plan

## Member

- Name：張耀騰
- GitHub：sparrom871-dot

## 1. What I Learned

在這門課中，我學習了如何將一般的統計分析程式轉換為完整且可重複執行的應用系統。過去主要著重於統計方法與分析結果，這次則進一步學習 Python Package、虛擬環境、Git、Pull Request、pytest、GitHub Actions、Docker、FastAPI、Streamlit 及 Docker Compose。

在專案開發過程中，我遇到 Docker Hub 發布失敗的問題，後來發現是 Access Token 的權限不足。重新設定具有讀取及寫入權限的 Token 後，成功透過 GitHub Actions 發布 Docker Image。這讓我了解自動化部署除了程式碼之外，也需要正確的環境設定及權限管理。

透過本專案，我對三個 R 有了更具體的理解：

- **Repeatability（可重複性）：** 在相同環境下，使用相同程式與資料重複執行，得到一致的結果。本專案的兩次本機執行結果完全相同。
- **Replicability（可複現性）：** 在略有差異的執行環境下，使用相同的分析流程得到一致的結果。本專案的本機與 Docker 執行結果完全相同。
- **Reproducibility（可再現性）：** 在明顯不同的條件下，例如獨立實作統計方法，仍能得到一致的結果。本專案尚未進行獨立實作驗證，但未來可以使用 R 重新實作相同的統計分析，並比較結果。

## 2. Application Plan

未來我希望將這門課學到的工程方法應用於自己的統計研究，尤其是 Gaussian Process 與 Bayesian Optimization 相關研究。

目前研究涉及資料前處理、模型配適、採集函數最佳化及多次重複實驗，因此程式版本、套件環境與實驗設定的一致性十分重要。

我計畫採取以下三個步驟：

| Step | Action | Schedule |
|---|---|---|
| 1 | 將研究程式模組化，使用 Git 管理程式版本與實驗設定 | 第 1 個月 |
| 2 | 建立測試程式，驗證模型預測、採集函數及實驗輸出 | 第 2 個月 |
| 3 | 使用 Docker 封裝研究環境，建立自動化測試及實驗執行流程 | 第 3 個月 |

成功的標準是能夠使用固定版本的程式、資料及實驗設定，在本機與 Docker 環境中取得符合容許誤差的結果，並讓其他研究人員能夠依照文件執行相同的實驗。

透過這些方法，我希望提升研究程式的可靠性、可維護性及研究結果的可信度。
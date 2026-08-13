簡單說明：抓取台積電（2330.TW）過去一個月開盤/收盤價

步驟：

1. 建議建立虛擬環境（可選）：

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

2. 安裝相依套件：

```bash
pip install -r requirements.txt
```

3. 執行抓取（預設抓過去 30 天）：

```bash
python fetch_tsmc.py
```

4. 參數說明：

- `--symbol` : 標的，預設 `2330.TW`
- `--days` : 要抓取的天數（預設 30）
- `--out` : 輸出 CSV 檔名（預設 `tsmc_last_month.csv`）

備註：yfinance 會抓取 Yahoo Finance 的歷史資料，若網路或 API 變動可能造成資料缺失。

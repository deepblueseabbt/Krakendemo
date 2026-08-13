#!/usr/bin/env python3
"""
簡單範例：抓取台積電（2330.TW）過去一個月的開盤/收盤價，並存為 CSV。
需求：pip install -r requirements.txt
"""
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta


def fetch_tsmc(symbol: str = "2330.TW", period_days: int = 30, out_file: str = "tsmc_last_month.csv") -> pd.DataFrame:
    end = datetime.now()
    start = end - timedelta(days=period_days)
    df = yf.download(symbol, start=start.strftime("%Y-%m-%d"), end=end.strftime("%Y-%m-%d"), progress=False)
    if df.empty:
        print("No data returned for", symbol)
        return df
    df = df[["Open", "Close"]]
    # remove timezone info if present
    if hasattr(df.index, "tz"):
        try:
            df.index = df.index.tz_localize(None)
        except Exception:
            pass
    df.to_csv(out_file)
    print(f"Saved {len(df)} rows to {out_file}")
    print(df)
    return df


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Fetch TSMC last month Open/Close prices")
    parser.add_argument("--symbol", default="2330.TW", help="Ticker symbol (default: 2330.TW)")
    parser.add_argument("--days", type=int, default=30, help="How many days back to fetch (default: 30)")
    parser.add_argument("--out", default="tsmc_last_month.csv", help="Output CSV file")
    args = parser.parse_args()

    fetch_tsmc(symbol=args.symbol, period_days=args.days, out_file=args.out)

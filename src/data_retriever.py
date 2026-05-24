import yfinance as yf
import pandas as pd

ticker_name = "NIFTYBEES.NS"
start_date = "2026-01-01"
end_date = "2026-02-28"
interval = "15m"

data = yf.download(
    tickers = ticker_name,
    interval = interval,
    period = "60d"
)

data.index = data.index.tz_convert('Asia/Kolkata')

data.to_csv("test_data.csv", index=True)
print(data.head())
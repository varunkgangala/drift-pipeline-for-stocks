import yfinance as yf
import os
import pandas as pd
def fetch_stock(symbol="RELIANCE.NS",period="60d"):
    path=f"data/raw/{symbol}_{period}.csv"
    if os.path.exists(path):
        return pd.read_csv(path)
    data=yf.download(symbol,period=period)
    data.reset_index(inplace=True)
    os.makedirs("data/raw",exist_ok=True)
    data.to_csv(path,index=False)
    return data
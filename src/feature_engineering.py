import os
import pandas as pd
def create_features(df,symbol="RELIANCE.NS",period="60d"):
    path=f"data/processed/{symbol}_{period}.csv"
    if os.path.exists(path):
        return pd.read_csv(path)
    df["returns"]=df["Close"].pct_change()
    df["volatility"]=df["returns"].rolling(5).std()
    df=df.dropna()
    os.makedirs("data/processed",exist_ok=True)
    df.to_csv(path,index=False)
    return df
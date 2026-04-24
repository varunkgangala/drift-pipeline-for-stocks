import streamlit as st
import mlflow
import matplotlib.pyplot as plt
from src.fetch_data import fetch_stock
from src.feature_engineering import create_features
from src.drift_detection import detect_drift

st.set_page_config(page_title="Quant Drift Dashboard",layout="wide")
st.title("Multi-Stock Drift Detection Dashboard")
symbols=st.sidebar.multiselect("Select Stocks",["RELIANCE.NS","TCS.NS","INFY.NS","HDFCBANK.NS","ICICIBANK.NS"],default=["RELIANCE.NS"])
period=st.sidebar.selectbox("Overall Period",["3mo","6mo","1y","2y"],index=2)
ref_period=st.sidebar.selectbox("Reference Period",["6mo","1y","2y"],index=1)
curr_period=st.sidebar.selectbox("Current Period",["15d","30d","60d"],index=1)

results=[]

for symbol in symbols:
    data=fetch_stock(symbol,period)
    data=create_features(data,symbol,period)
    ref=fetch_stock(symbol,ref_period)
    curr=fetch_stock(symbol,curr_period)
    ref=create_features(ref,symbol,ref_period)
    curr=create_features(curr,symbol,curr_period)

    if len(ref)<10 or len(curr)<10:
        continue
    result_ret=detect_drift(ref,curr,"returns")
    result_vol=detect_drift(ref,curr,"volatility")
    results.append((symbol,result_ret,result_vol,ref,curr,data))

    mlflow.set_experiment("quant_drift_streamlit")
    with mlflow.start_run():
        mlflow.log_param("symbol",symbol)
        mlflow.log_metric("p_value_returns",result_ret["p_value"])
        mlflow.log_metric("p_value_volatility",result_vol["p_value"])

st.subheader("Drift Summary")

for symbol,result_ret,result_vol,ref,curr,data in results:
    st.write(f"{symbol}")
    col1,col2=st.columns(2)
    col1.metric("Returns Drift","YES" if result_ret["drift"] else "NO")
    col2.metric("Volatility Drift","YES" if result_vol["drift"] else "NO")
    st.write("Returns Mean Ref",round(ref["returns"].mean(),6))
    st.write("Returns Mean Curr",round(curr["returns"].mean(),6))
    st.line_chart(data["Close"])

    fig,ax=plt.subplots()
    ax.hist(ref["returns"],bins=30,alpha=0.5,label="Reference")
    ax.hist(curr["returns"],bins=30,alpha=0.5,label="Current")
    ax.legend()
    ax.set_title(f"{symbol} Returns Drift")
    st.pyplot(fig)

    fig2,ax2=plt.subplots()
    ax2.hist(ref["volatility"],bins=30,alpha=0.5,label="Reference")
    ax2.hist(curr["volatility"],bins=30,alpha=0.5,label="Current")
    ax2.legend()
    ax2.set_title(f"{symbol} Volatility Drift")
    st.pyplot(fig2)

st.subheader("Summary Table")
summary_data=[{"Stock":s,"Returns Drift":r["drift"],"Volatility Drift":v["drift"]}for s,r,v,_,_,_ in results]
st.dataframe(summary_data)
# drift-pipeline-for-stocks

## Overview

This project implements a quantitative monitoring system to detect distribution shifts in stock market features. It compares historical and recent data using statistical testing to identify potential market regime changes.

## Features

* Multi-stock drift detection
* Statistical testing using Kolmogorov-Smirnov test
* Feature engineering (returns and volatility)
* Interactive dashboard using Streamlit
* Experiment tracking using MLflow

## Tech Stack

* Python
* Pandas
* NumPy
* SciPy
* Streamlit
* MLflow
* Matplotlib

## Project Structure

```
drift_pipeline/
│── data/
│── src/
│   ├── fetch_data.py
│   ├── drift_detection.py
│   ├── feature_engineering.py
│── app.py
│── requirements.txt
```

## Installation

```
pip install -r requirements.txt
```

## Usage

```
streamlit run app.py
```

## Methodology

* Fetch historical stock data using yfinance
* Generate features such as returns and rolling volatility
* Split dataset into reference and current windows
* Apply KS-test to detect drift
* Visualize distributions and results

## Output

* P-value indicating distribution similarity
* Drift detection flag
* Distribution comparison plots
* Summary table across multiple stocks

## Use Cases

* Market regime detection
* Monitoring data pipelines in quant systems
* Pre-check for model stability in trading strategies

## Future Improvements

* Add rolling drift detection over time
* Integrate alerting system
* Expand to multiple features and asset classes
* Deploy using Docker

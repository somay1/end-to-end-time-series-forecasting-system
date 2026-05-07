# End-to-End Time Series Forecasting System with API

## Objective

The objective of this project is to build a production-ready time series forecasting system capable of forecasting the next 8 weeks of sales for different states using historical sales data.

The system includes:
- Multiple forecasting models
- Model comparison and selection
- Feature engineering
- REST API deployment using FastAPI

---

# Dataset

The dataset contains historical state-wise sales information with date-based observations.

---

# Models Implemented

The following forecasting models were implemented and compared:

1. ARIMA
2. Facebook Prophet
3. XGBoost
4. LSTM

---

# Feature Engineering

The following features were created:

- lag_1
- lag_7
- lag_30
- rolling_mean_7
- rolling_std_7
- day_of_week
- month
- is_holiday

These features helped the models capture:
- trend
- seasonality
- temporal dependencies

---

# Train-Test Split

Time-series-based train-test split was used to avoid data leakage.

The final 8 weeks were used as test data.

---

# Model Evaluation

Models were evaluated using Mean Absolute Error (MAE).

| Model | MAE |
|---|---|
| ARIMA | 1.06e+07 |
| Prophet | 1.31e+08 |
| XGBoost | 2.78e+06 |
| LSTM | 2.03e+08 |

---

# Best Model Selection

XGBoost achieved the lowest MAE and was selected as the final production model.

---

# API Deployment

The final XGBoost model was deployed using FastAPI.

## Run API

```bash
uvicorn app:app --reload
from fastapi import FastAPI
import joblib
import pandas as pd

# Load model
model = joblib.load("model.pkl")

# Create FastAPI app
app = FastAPI()

# Home route
@app.get("/")
def home():
    return {"message": "Sales Forecast API Running"}

# Prediction route
@app.post("/predict")
def predict(data: dict):

    try:
        # Convert input to dataframe
        df = pd.DataFrame([data])

        # EXACT feature order used during training
        features = [
            "lag_1",
            "lag_30",
            "lag_7",
            "rolling_mean_7",
            "rolling_std_7",
            "day_of_week",
            "month",
            "is_holiday"
        ]

        df = df[features]

        # Make prediction
        pred = model.predict(df)

        return {
            "prediction": float(pred[0])
        }

    except Exception as e:
        return {
            "error": str(e)
        }
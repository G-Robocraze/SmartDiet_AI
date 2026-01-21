import joblib
import pandas as pd
from datetime import datetime, timedelta

def predict_next_day(model_path="grocery_usage_predictor.pkl", data_path="feature_engineered_data.csv"):
    model = joblib.load(model_path)
    df = pd.read_csv(data_path)

    # Use the latest record to build prediction input
    last_row = df.iloc[-1]

    tomorrow_dow = (pd.to_datetime(last_row["timestamp"]) + timedelta(days=1)).dayofweek

    X_pred = pd.DataFrame([{
        "dayofweek": tomorrow_dow,
        "sugar_avg3": last_row["sugar_avg3"],
        "rice_avg3": last_row["rice_avg3"],
        "wheat_avg3": last_row["wheat_avg3"],
        "sugar_avg7": last_row["sugar_avg7"],
        "rice_avg7": last_row["rice_avg7"],
        "wheat_avg7": last_row["wheat_avg7"],
        "sugar_stock": max(last_row["sugar"] - last_row["sugar_used"], 0),
        "rice_stock": max(last_row["rice"] - last_row["rice_used"], 0),
        "wheat_stock": max(last_row["wheat"] - last_row["wheat_used"], 0)
    }])

    prediction = model.predict(X_pred)[0]
    return {
        'sugar': round(prediction[0], 3),
        'rice': round(prediction[1], 3),
        'wheat': round(prediction[2], 3)
    }

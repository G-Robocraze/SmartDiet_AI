import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

def train_model(data_path="feature_engineered_data.csv", model_path="grocery_usage_predictor.pkl"):
    df = pd.read_csv(data_path)

    # Features and target
    feature_cols = [
        "dayofweek",
        "sugar_avg3", "rice_avg3", "wheat_avg3",
        "sugar_avg7", "rice_avg7", "wheat_avg7",
        "sugar_stock", "rice_stock", "wheat_stock"
    ]
    target_cols = ["sugar_used", "rice_used", "wheat_used"]

    X = df[feature_cols]
    y = df[target_cols]

    # Train model
    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X, y)

    # Save model
    joblib.dump(model, model_path)
    print(f"✅ Model trained and saved to {model_path}")

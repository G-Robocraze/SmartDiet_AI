import pandas as pd
import os

def engineer_features(input_path="grocery_data.csv", output_path="feature_engineered_data.csv"):
    if not os.path.exists(input_path):
        print("❌ Input CSV not found.")
        return

    df = pd.read_csv(input_path)

    # Ensure timestamp column exists and sort it
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.sort_values("timestamp").reset_index(drop=True)

    # Compute daily usage (positive only)
    df["sugar_used"] = df["sugar"].shift(1) - df["sugar"]
    df["rice_used"] = df["rice"].shift(1) - df["rice"]
    df["wheat_used"] = df["wheat"].shift(1) - df["wheat"]

    # Remove first row (NaNs from shift)
    df = df.dropna(subset=["sugar_used", "rice_used", "wheat_used"])

    # Replace negative values (refills) with 0 usage
    for col in ["sugar_used", "rice_used", "wheat_used"]:
        df.loc[df[col] < 0, col] = 0

    # Add extra features
    df["dayofweek"] = df["timestamp"].dt.dayofweek
    df["sugar_avg3"] = df["sugar_used"].rolling(3, min_periods=1).mean()
    df["rice_avg3"] = df["rice_used"].rolling(3, min_periods=1).mean()
    df["wheat_avg3"] = df["wheat_used"].rolling(3, min_periods=1).mean()
    df["sugar_avg7"] = df["sugar_used"].rolling(7, min_periods=1).mean()
    df["rice_avg7"] = df["rice_used"].rolling(7, min_periods=1).mean()
    df["wheat_avg7"] = df["wheat_used"].rolling(7, min_periods=1).mean()

    # Keep stock levels
    df["sugar_stock"] = df["sugar"]
    df["rice_stock"] = df["rice"]
    df["wheat_stock"] = df["wheat"]

    # Save engineered dataset
    df.to_csv(output_path, index=False)
    print(f"✅ Feature engineered dataset saved to {output_path}")

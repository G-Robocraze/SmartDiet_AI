# libs/diet_suggestion.py
import pandas as pd

def suggest_weekly_plan(data_path="feature_engineered_data.csv"):
    # Healthy daily consumption limits (kg)
    healthy_limits = {
        "sugar": 0.08,  # a bit less than your warning limit
        "rice": 0.25,
        "wheat": 0.20
    }

    # Load latest data
    df = pd.read_csv(data_path)
    last_row = df.iloc[-1]

    # Current stock levels
    stock = {
        "sugar": last_row["sugar"],
        "rice": last_row["rice"],
        "wheat": last_row["wheat"]
    }

    # Suggest plan for 7 days
    plan = {"sugar": [], "rice": [], "wheat": []}
    for day in range(7):
        for item in ["sugar", "rice", "wheat"]:
            # Suggest min(healthy limit, stock left / days left)
            suggested = min(healthy_limits[item], stock[item] / (7 - day))
            plan[item].append(round(suggested, 3))
            stock[item] = max(stock[item] - suggested, 0)

    # Convert to DataFrame for nice display
    plan_df = pd.DataFrame(plan)
    plan_df.index = [f"Day {i+1}" for i in range(7)]

    return plan_df

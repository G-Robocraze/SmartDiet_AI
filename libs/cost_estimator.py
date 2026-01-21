# libs/cost_estimator.py
def estimate_cost(prediction):
    prices = {'sugar': 45, 'rice': 60, 'wheat': 55}  # ₹ per kg

    daily_cost = sum(prediction[item] * prices[item] for item in prediction)
    monthly_cost = daily_cost * 30

    return round(daily_cost, 2), round(monthly_cost, 2)

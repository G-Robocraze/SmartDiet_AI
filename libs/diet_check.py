# libs/diet_check.py
def check_diet(prediction):
    limits = {'sugar': 0.1, 'rice': 0.3, 'wheat': 0.25}  # in kg

    warnings = []
    for item, usage in prediction.items():
        if usage > limits[item]:
            warnings.append(f"⚠️ {item.capitalize()} usage ({usage}kg) exceeds daily recommended ({limits[item]}kg)")

    return warnings if warnings else ["✅ All predicted usages are within safe limits."]

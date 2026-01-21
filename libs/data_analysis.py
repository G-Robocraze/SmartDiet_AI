import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("grocery_data.csv", parse_dates=["timestamp"])

# Calculate daily consumption
df["sugar_used"] = df["sugar"].shift(1) - df["sugar"]
df["rice_used"] = df["rice"].shift(1) - df["rice"]
df["wheat_used"] = df["wheat"].shift(1) - df["wheat"]
df = df.dropna()

# Print statistics
print("\nAverage daily usage (kg):")
print(df[["sugar_used", "rice_used", "wheat_used"]].mean())

print("\nMax daily usage (kg):")
print(df[["sugar_used", "rice_used", "wheat_used"]].max())

print("\nMin daily usage (kg):")
print(df[["sugar_used", "rice_used", "wheat_used"]].min())

# Optional: Plot usage trends
df.plot(x="timestamp", y=["sugar_used", "rice_used", "wheat_used"], kind="line", title="Daily Grocery Usage")
plt.ylabel("Daily Usage (kg)")
plt.grid(True)
plt.tight_layout()
plt.show()

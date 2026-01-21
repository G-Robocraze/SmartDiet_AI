import requests
import pandas as pd
from datetime import datetime
import os

CHANNEL_ID = "3020678"
READ_API_KEY = "FGH0LI5QXNWF9PK7"

def fetch_all_thingspeak_data():
    url = f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds.json"
    params = {
        "api_key": READ_API_KEY,
        "results": 8000
    }

    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()
        feeds = data.get("feeds", [])
        records = []
        for feed in feeds:
            try:
                sugar = float(feed["field1"])
                rice = float(feed["field2"])
                wheat = float(feed["field3"])
                timestamp = feed["created_at"]
                dt = datetime.strptime(timestamp, "%Y-%m-%dT%H:%M:%SZ")
                record = {
                    "timestamp": dt.strftime("%Y-%m-%d %H:%M:%S"),
                    "sugar": sugar,
                    "rice": rice,
                    "wheat": wheat
                }
                records.append(record)
            except (TypeError, ValueError):
                continue
        return pd.DataFrame(records)
    else:
        print(f"❌ Error fetching data: {response.status_code}")
        return pd.DataFrame()


def update_csv(file_path="grocery_data.csv"):
    df_new = fetch_all_thingspeak_data()
    if df_new.empty:
        print("❌ No valid data fetched from ThingSpeak.")
        return

    # If file doesn't exist, create it
    if not os.path.exists(file_path):
        df_new.to_csv(file_path, index=False)
        print("✅ Grocery data file created with fetched records.")
        return

    # Load existing data
    df_existing = pd.read_csv(file_path)
    
    # Convert timestamps to full datetime string format
    df_existing["timestamp"] = pd.to_datetime(df_existing["timestamp"]).dt.strftime("%Y-%m-%d %H:%M:%S")
    df_new["timestamp"] = pd.to_datetime(df_new["timestamp"]).dt.strftime("%Y-%m-%d %H:%M:%S")

    # Filter only truly new entries
    new_entries = df_new[~df_new["timestamp"].isin(df_existing["timestamp"])]

    if new_entries.empty:
        print("ℹ️ No new entries to add.")
        return

    df_combined = pd.concat([df_existing, new_entries], ignore_index=True)
    df_combined.to_csv(file_path, index=False)
    print(f"✅ Appended {len(new_entries)} new entries to the dataset.")

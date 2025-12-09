import json
import os
import pandas as pd
import glob
from pathlib import Path

def transform_weather_data():
    base_dir = Path(__file__).resolve().parents[1]
    raw_dir = base_dir / "Data" / "raw"
    staged_dir = base_dir / "Data" / "staged"

    staged_dir.mkdir(parents=True, exist_ok=True)

    # Find latest raw weather file
    json_files = sorted(raw_dir.glob("weather_*.json"))
    latest_file = json_files[-1]

    print(f"Using file: {latest_file}")

    # Load JSON data
    with open(latest_file, "r") as f:
        data = json.load(f)

    hourly = data["hourly"]

    # Create DF
    df = pd.DataFrame({
        "time": hourly["time"],
        "temperature_C": hourly["temperature_2m"],
        "humidity_percent": hourly["relative_humidity_2m"],
        "wind_speed_kmph": hourly["wind_speed_10m"]
    })

    # Add metadata columns
    df["city"] = "Hyderabad"
    df["extracted_at"] = pd.Timestamp.now()

    # Save cleaned file
    output_path = staged_dir / "weather_cleaned.csv"
    df.to_csv(output_path, index=False)

    print(f"Transformed {len(df)} weather records saved to: {output_path}")
    return df

if __name__ == "__main__":
    transform_weather_data()

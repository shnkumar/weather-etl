import pandas as pd
from config import settings
from src.extract import fetch_weather
from src.transform import to_dataframe
from src.load import save_csv


def run():
    frames = []
    for city, (lat, lon) in settings.CITIES.items():
        print(f"Fetching {city}...")
        raw = fetch_weather(city, lat, lon)      # Extract
        frames.append(to_dataframe(city, raw))   # Transform

    result = pd.concat(frames, ignore_index=True)
    save_csv(result)                             # Load
    print(result.head())


if __name__ == "__main__":
    run()
    print("Weather ETL process completed successfully.")
    print(f"Raw data saved to: {settings.RAW_DIR}")
    print(f"Processed data saved to: {settings.PROCESSED_DIR}")
    

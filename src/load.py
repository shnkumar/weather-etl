import os
from config import settings


def save_csv(df, filename="weather_report.csv"):
    """Write the final table to a CSV file."""
    os.makedirs(settings.PROCESSED_DIR, exist_ok=True)
    path = os.path.join(settings.PROCESSED_DIR, filename)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")

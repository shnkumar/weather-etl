import json
import os
import requests
from config import settings


def fetch_weather(city, lat, lon):
    """Call the weather API for one city and return the JSON."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": settings.HOURLY_FIELDS,
        "timezone": "auto",
        "forecast_days": settings.FORECAST_DAYS,
    }
    response = requests.get(settings.API_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    # Save the raw response exactly as received
    os.makedirs(settings.RAW_DIR, exist_ok=True)
    path = os.path.join(settings.RAW_DIR, f"{city.replace(' ', '_')}.json")
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

    return data

API_URL = "https://api.open-meteo.com/v1/forecast"

# City name -> (latitude, longitude)
CITIES = {
    "Hyderabad": (17.3850, 78.4867),
}

HOURLY_FIELDS = "temperature_2m,relative_humidity_2m,wind_speed_10m,wind_speed_80m,wind_direction_10m,wind_direction_80m,cloudcover_low,cloudcover_mid,cloudcover_high,precipitation_probability,rain,snowfall,weathercode"
FORECAST_DAYS = 2

RAW_DIR = "data/raw"
PROCESSED_DIR = "data/processed"

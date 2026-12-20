import pandas as pd


def to_dataframe(city, data):
    """Convert the API JSON into a clean table."""
    df = pd.DataFrame(data["hourly"])
    df["time"] = pd.to_datetime(df["time"])
    df.insert(0, "city", city)
    df = df.rename(columns={
        "temperature_2m": "temp_c",
        "relative_humidity_2m": "humidity_pct",
        "precipitation": "precip_mm",
    })
    return df

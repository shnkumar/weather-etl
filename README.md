A small data engineering project that pulls hourly weather forecasts from the
free [Open-Meteo API](https://open-meteo.com/), cleans them with pandas, and
saves the result as a CSV file. No API key is needed.

## How it works

1. **Extract**: `src/extract.py` calls the API for each city and saves the raw JSON to `data/raw/`.
2. **Transform**: `src/transform.py` flattens the JSON into a table (one row per hour) and renames columns.
3. **Load**: `src/load.py` writes the combined table to `data/processed/weather_report.csv`.

`main.py` runs the three steps for every city listed in `config/settings.py`.

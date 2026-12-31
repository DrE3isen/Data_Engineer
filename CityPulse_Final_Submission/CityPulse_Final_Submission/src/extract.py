from __future__ import annotations

from pathlib import Path
from typing import Iterable
import warnings

import pandas as pd
import requests

OPEN_METEO_ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"

# Put this script in the project root or in a src/ or scripts/ folder.
PROJECT_DIR = Path(__file__).resolve().parent
if PROJECT_DIR.name.lower() in {"src", "scripts"}:
    PROJECT_DIR = PROJECT_DIR.parent
DEFAULT_RAW_DIR = PROJECT_DIR / "data" / "raw"

# Read identifiers as text: numeric parsing would turn station "3113.10" into 3113.1
ID_DTYPES = {
    column: str
    for column in ("trip_id", "station_id", "start_station_id", "end_station_id", "Station_ID")
}

# IDs and coordinates match the supplied January 2025 weather CSV.
DEFAULT_WEATHER_LOCATIONS = [
    {
        "location_id": "NYC",
        "location_name": "New York City",
        "country": "United States",
        "latitude": 40.7128,
        "longitude": -74.0060,
    },
    {
        "location_id": "JERSEY_CITY",
        "location_name": "Jersey City",
        "country": "United States",
        "latitude": 40.7178,
        "longitude": -74.0431,
    },
    {
        "location_id": "HOBOKEN",
        "location_name": "Hoboken",
        "country": "United States",
        "latitude": 40.7357,
        "longitude": -74.0304,
    },
]

WEATHER_COLUMNS = [
    "Location_ID",
    "Location_Name",
    "Country",
    "Date",
    "Temperature_Celsius",
    "Rainfall_mm",
    "Relative_Humidity_Percent",
    "Wind_Speed_kmh",
]


def _normalize_columns(
    df: pd.DataFrame,
    names: dict[str, str],
) -> pd.DataFrame:
    """Rename recognized columns, ignoring case and surrounding spaces."""
    rename_map = {}
    for column in df.columns:
        key = str(column).strip().lower()
        if key in names:
            rename_map[column] = names[key]
    return df.rename(columns=rename_map)


def fetch_weather_from_api(
    locations: Iterable[dict] | None = None,
    start_date: str = "2025-01-01",
    end_date: str = "2025-01-31",
    timezone: str = "America/New_York",
) -> pd.DataFrame:
    """
    Fetch hourly historical weather from Open-Meteo and aggregate it daily.
    Daily values: mean temperature, total rain (snowfall excluded), mean humidity,
    and maximum hourly wind speed.
    """
    if locations is None:
        locations = DEFAULT_WEATHER_LOCATIONS

    frames: list[pd.DataFrame] = []
    hourly_fields = [
        "time",
        "temperature_2m",
        "rain",
        "relative_humidity_2m",
        "wind_speed_10m",
    ]

    for loc in locations:
        params = {
            "latitude": loc["latitude"],
            "longitude": loc["longitude"],
            "start_date": start_date,
            "end_date": end_date,
            "hourly": hourly_fields[1:],
            "timezone": timezone,
            "temperature_unit": "celsius",
            "wind_speed_unit": "kmh",
            "precipitation_unit": "mm",
        }

        response = requests.get(
            OPEN_METEO_ARCHIVE_URL,
            params=params,
            timeout=30,
        )
        response.raise_for_status()
        payload = response.json()
        hourly = payload.get("hourly")

        if not hourly:
            raise ValueError(
                f"Open-Meteo returned no hourly data for {loc['location_name']}."
            )

        missing = [field for field in hourly_fields if field not in hourly]
        if missing:
            raise ValueError(
                f"Open-Meteo response for {loc['location_name']} is missing: {missing}"
            )

        hourly_df = pd.DataFrame(
            {
                "Date": pd.to_datetime(hourly["time"], errors="coerce"),
                "Temperature_Celsius": hourly["temperature_2m"],
                "Rainfall_mm": hourly["rain"],
                "Relative_Humidity_Percent": hourly["relative_humidity_2m"],
                "Wind_Speed_kmh": hourly["wind_speed_10m"],
            }
        )
        hourly_df = hourly_df.dropna(subset=["Date"])
        hourly_df["Date"] = hourly_df["Date"].dt.normalize()

        daily_df = hourly_df.groupby("Date", as_index=False).agg(
            {
                "Temperature_Celsius": "mean",
                "Rainfall_mm": "sum",
                "Relative_Humidity_Percent": "mean",
                "Wind_Speed_kmh": "max",
            }
        )
        daily_df.insert(0, "Country", loc["country"])
        daily_df.insert(0, "Location_Name", loc["location_name"])
        daily_df.insert(0, "Location_ID", loc["location_id"])
        frames.append(daily_df)

    if not frames:
        return pd.DataFrame(columns=WEATHER_COLUMNS)

    return pd.concat(frames, ignore_index=True)[WEATHER_COLUMNS]


def load_weather_data(
    file_path: str | Path = DEFAULT_RAW_DIR / "weather_data_jan_2025.csv",
) -> pd.DataFrame:
    """
    Load and validate the supplied daily weather CSV (offline backup).

    Its Rainfall_mm column equals the API's total precipitation, which includes melted snow,
    while fetch_weather_from_api uses rain only. Rainy-day counts therefore differ: 9 days
    in this file and 4 days from the API for January 2025.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Weather data file not found: {path}")

    df = pd.read_csv(path)
    df = _normalize_columns(
        df,
        {
            "location_id": "Location_ID",
            "location_name": "Location_Name",
            "country": "Country",
            "date": "Date",
            "temperature_celsius": "Temperature_Celsius",
            "rainfall_mm": "Rainfall_mm",
            "relative_humidity_percent": "Relative_Humidity_Percent",
            "wind_speed_kmh": "Wind_Speed_kmh",
        },
    )

    missing = [column for column in WEATHER_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"Weather CSV is missing required columns: {missing}")

    df = df[WEATHER_COLUMNS].copy()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    bad_dates = df["Date"].isna()
    if bad_dates.any():
        warnings.warn(f"Skipping {bad_dates.sum()} weather rows with invalid dates.")
        df = df.loc[~bad_dates].copy()

    return df.reset_index(drop=True)


def load_mobility_data(
    trips_path: str | Path = DEFAULT_RAW_DIR / "mobility_trips_jan_2025_sample.csv",
    locations_path: str | Path = DEFAULT_RAW_DIR / "mobility_locations_jan_2025.csv",
    stations_path: str | Path | None = DEFAULT_RAW_DIR / "mobility_stations_jan_2025_sample.csv",
    default_transport_mode: str = "Bicycle Share",
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame | None]:
    """Load the supplied Citi Bike trip sample, city mapping, and station sample."""
    trips_file = Path(trips_path)
    locations_file = Path(locations_path)

    if not trips_file.exists():
        raise FileNotFoundError(f"Mobility trips file not found: {trips_file}")
    if not locations_file.exists():
        raise FileNotFoundError(f"Mobility locations file not found: {locations_file}")

    trips = pd.read_csv(trips_file, dtype=ID_DTYPES)
    trips = _normalize_columns(
        trips,
        {
            "trip_id": "Trip_ID",
            "started_at": "Trip_Timestamp",
            "trip_timestamp": "Trip_Timestamp",
            "pickup_datetime": "Trip_Timestamp",
            "timestamp": "Trip_Timestamp",
            "date": "Trip_Timestamp",
            "ended_at": "End_Timestamp",
            "end_timestamp": "End_Timestamp",
            "location_id": "Location_ID",
            "city_id": "Location_ID",
            "pulocationid": "Location_ID",
            "location_name": "Location_Name",
            "station_id": "Start_Station_ID",
            "start_station_id": "Start_Station_ID",
            "station_name": "Start_Station_Name",
            "start_station_name": "Start_Station_Name",
            "trip_count": "Trip_Count",
            "count": "Trip_Count",
            "transport_mode": "Transport_Mode",
            "rideable_type": "Rideable_Type",
            "member_casual": "Member_Type",
        },
    )

    if "Trip_Timestamp" not in trips.columns:
        raise ValueError("Mobility trips must include a start timestamp column.")
    if "Location_ID" not in trips.columns:
        raise ValueError("Mobility trips must include a Location_ID column.")

    trips["Trip_Timestamp"] = pd.to_datetime(
        trips["Trip_Timestamp"], errors="coerce"
    )
    trips["Date"] = trips["Trip_Timestamp"].dt.normalize()
    if "End_Timestamp" in trips.columns:
        trips["End_Timestamp"] = pd.to_datetime(
            trips["End_Timestamp"], errors="coerce"
        )

    valid = trips["Trip_Timestamp"].notna() & trips["Location_ID"].notna()
    if (~valid).any():
        warnings.warn(f"Skipping {(~valid).sum()} mobility rows with missing time or location.")
    trips = trips.loc[valid].copy()

    if trips.empty:
        raise ValueError("No valid mobility rows remain after checking time and location.")

    if "Trip_Count" not in trips.columns:
        trips["Trip_Count"] = 1
    else:
        trips["Trip_Count"] = pd.to_numeric(trips["Trip_Count"], errors="coerce")
        valid_counts = trips["Trip_Count"].notna() & (trips["Trip_Count"] >= 0)
        if (~valid_counts).any():
            warnings.warn(f"Skipping {(~valid_counts).sum()} mobility rows with invalid trip counts.")
        trips = trips.loc[valid_counts].copy()

    if "Transport_Mode" not in trips.columns:
        trips["Transport_Mode"] = default_transport_mode
    else:
        trips["Transport_Mode"] = trips["Transport_Mode"].fillna(default_transport_mode)

    locations = pd.read_csv(locations_file)
    locations = _normalize_columns(
        locations,
        {
            "location_id": "Location_ID",
            "location_name": "Location_Name",
            "area_or_district": "Area_or_District",
            "transport_mode": "Transport_Mode",
        },
    )
    if "Location_ID" not in locations.columns:
        raise ValueError("Mobility locations CSV must include Location_ID.")
    if "Transport_Mode" not in locations.columns:
        locations["Transport_Mode"] = default_transport_mode
    else:
        locations["Transport_Mode"] = locations["Transport_Mode"].fillna(
            default_transport_mode
        )

    stations: pd.DataFrame | None = None
    if stations_path is not None and Path(stations_path).exists():
        stations = pd.read_csv(stations_path, dtype=ID_DTYPES)
        stations = _normalize_columns(
            stations,
            {
                "station_id": "Station_ID",
                "station_name": "Station_Name",
                "city_id": "City_ID",
                "area_or_district": "Area_or_District",
                "transport_mode": "Transport_Mode",
                "latitude": "Latitude",
                "longitude": "Longitude",
            },
        )
        if "Transport_Mode" not in stations.columns:
            stations["Transport_Mode"] = default_transport_mode

    return trips.reset_index(drop=True), locations, stations


def get_dataset_documentation() -> dict[str, dict[str, str]]:
    """Return source, date range, and field descriptions for the report."""
    return {
        "weather_data": {
            "source": "Open-Meteo Historical Weather API",
            "period": "2025-01-01 to 2025-01-31; daily records for NYC, Jersey City, and Hoboken",
            "fields": ", ".join(WEATHER_COLUMNS),
        },
        "mobility_trips": {
            "source": "Citi Bike official January 2025 system data; 10,000-trip sample",
            "period": "Trips starting from 2025-01-01 through 2025-01-31",
            "fields": "Trip_ID, Trip_Timestamp, End_Timestamp, Date, Location_ID, Start_Station_ID, Trip_Count, Transport_Mode, and source trip attributes",
        },
        "mobility_locations": {
            "source": "Project mapping based on the Citi Bike trip coverage; NYC ID links trips to NYC weather",
            "period": "January 2025 project dataset",
            "fields": "Location_ID, Location_Name, Area_or_District, Transport_Mode",
        },
        "mobility_stations": {
            "source": "Unique start stations observed in the 10,000-trip Citi Bike sample",
            "period": "January 2025 sample only; not a complete station registry",
            "fields": "Station_ID, Station_Name, City_ID, Area_or_District, Transport_Mode, Latitude, Longitude",
        },
    }


def run_extraction(
    use_weather_api: bool = False,
    default_transport_mode: str = "Bicycle Share",
) -> dict[str, pd.DataFrame | None]:
    """
    Load prepared CSVs by default. Set use_weather_api=True to retrieve
    weather from Open-Meteo instead of reading the weather CSV.
    """
    if use_weather_api:
        weather_data = fetch_weather_from_api()
    else:
        weather_data = load_weather_data()

    mobility_trips, mobility_locations, mobility_stations = load_mobility_data(
        default_transport_mode=default_transport_mode
    )
    return {
        "weather_data": weather_data,
        "mobility_trips": mobility_trips,
        "mobility_locations": mobility_locations,
        "mobility_stations": mobility_stations,
    }


if __name__ == "__main__":
    datasets = run_extraction()
    for name, df in datasets.items():
        if df is not None:
            print(f"\n=== {name} ({df.shape[0]} rows, {df.shape[1]} columns) ===")
            print("Columns:", df.columns.tolist())
            print("Missing values:\n", df.isna().sum()[df.isna().sum() > 0])
            print(df.head(3))
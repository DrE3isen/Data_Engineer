from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd
import requests

OPEN_METEO_ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"


def fetch_weather_data(
    locations: Iterable[dict],
    start_date: str,
    end_date: str,
    timezone: str = "auto",
) -> pd.DataFrame:
    """
    Fetch historical daily/hourly weather data from Open-Meteo for multiple locations
    and return a standardized DataFrame named weather_data.
    """
    frames: list[pd.DataFrame] = []

    for loc in locations:
        params = {
            "latitude": loc["latitude"],
            "longitude": loc["longitude"],
            "start_date": start_date,
            "end_date": end_date,
            "daily": [
                "temperature_2m_mean",
                "precipitation_sum",
                "relative_humidity_2m_mean",
                "wind_speed_10m_max",
            ],
            "timezone": timezone,
        }

        response = requests.get(OPEN_METEO_ARCHIVE_URL, params=params, timeout=30)
        response.raise_for_status()
        daily = response.json().get("daily", {})

        df_loc = pd.DataFrame(
            {
                "Location_ID": loc["location_id"],
                "Location_Name": loc["location_name"],
                "Country": loc["country"],
                "Date": pd.to_datetime(daily.get("time", [])),
                "Temperature_Celsius": daily.get("temperature_2m_mean", []),
                "Rainfall_mm": daily.get("precipitation_sum", []),
                "Relative_Humidity_Percent": daily.get("relative_humidity_2m_mean", []),
                "Wind_Speed_kmh": daily.get("wind_speed_10m_max", []),
            }
        )
        frames.append(df_loc)

    if not frames:
        return pd.DataFrame(
            columns=[
                "Location_ID",
                "Location_Name",
                "Country",
                "Date",
                "Temperature_Celsius",
                "Rainfall_mm",
                "Relative_Humidity_Percent",
                "Wind_Speed_kmh",
            ]
        )

    weather_data = pd.concat(frames, ignore_index=True)
    return weather_data


def load_mobility_data(
    file_path: str | Path,
    default_transport_mode: str = "Urban Transit / Ride",
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Reusable loader for mobility trip records.
    Returns (mobility_trips, mobility_locations).

    Expected source columns (flexible mapping for common trip CSVs):
    - timestamp/date column: pickup_datetime, timestamp, date, or started_at
    - location/station id: PULocationID, location_id, station_id, or start_station_id
    - location/station name (optional): location_name, station_name, or zone
    - area/district (optional): borough, area, or district
    - trip count (optional): trip_count or count (defaults to 1 per row)
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Mobility data file not found: {path}")

    if path.suffix.lower() == ".parquet":
        raw_df = pd.read_parquet(path)
    else:
        raw_df = pd.read_csv(path)

    # Normalize column names for flexible matching
    col_map = {c.lower().strip(): c for c in raw_df.columns}

    def pick_col(candidates: list[str]) -> str | None:
        for cand in candidates:
            if cand.lower() in col_map:
                return col_map[cand.lower()]
        return None

    ts_col = pick_col(["pickup_datetime", "timestamp", "datetime", "date", "started_at"])
    loc_id_col = pick_col(["pulocationid", "location_id", "station_id", "start_station_id"])
    loc_name_col = pick_col(["location_name", "station_name", "zone"])
    area_col = pick_col(["borough", "area_or_district", "area", "district"])
    count_col = pick_col(["trip_count", "count", "trips"])

    if ts_col is None or loc_id_col is None:
        raise ValueError(
            "Dataset must contain a timestamp/date column and a location/station ID column."
        )

    mobility_trips = pd.DataFrame(
        {
            "Trip_Timestamp": pd.to_datetime(raw_df[ts_col], errors="coerce"),
            "Date": pd.to_datetime(raw_df[ts_col], errors="coerce").dt.normalize(),
            "Location_ID": raw_df[loc_id_col],
            "Trip_Count": raw_df[count_col] if count_col else 1,
            "Transport_Mode": default_transport_mode,
        }
    )

    locations_df = pd.DataFrame(
        {
            "Location_ID": raw_df[loc_id_col],
            "Location_Name": (
                raw_df[loc_name_col]
                if loc_name_col
                else raw_df[loc_id_col].astype(str).radd("Location_")
            ),
            "Area_or_District": (
                raw_df[area_col] if area_col else "Unspecified"
            ),
            "Transport_Mode": default_transport_mode,
        }
    )

    mobility_locations = (
        locations_df.dropna(subset=["Location_ID"])
        .drop_duplicates(subset=["Location_ID"])
        .reset_index(drop=True)
    )

    return mobility_trips, mobility_locations
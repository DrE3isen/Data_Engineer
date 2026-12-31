from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

try:
    from src.extract import run_extraction
except ModuleNotFoundError:
    from extract import run_extraction

DEFAULT_PROCESSED_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"

DEFAULT_HEAVY_RAIN_THRESHOLD_MM = 10.0
DEFAULT_HIGH_WIND_THRESHOLD_KMH = 35.0


def transform_weather_data(
    weather_df: pd.DataFrame,
    heavy_rain_threshold_mm: float = DEFAULT_HEAVY_RAIN_THRESHOLD_MM,
    high_wind_threshold_kmh: float = DEFAULT_HIGH_WIND_THRESHOLD_KMH,
    impute_missing_rain_as_zero: bool = True,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """
    Clean and engineer features on daily weather_data:
    1. Drop missing Location_ID/Date before string cast, normalize Date, deduplicate.
    2. Validate physical ranges, handle missing values with documented assumptions.
    3. Engineer Heavy_Rain_Flag, High_Wind_Flag, and Weather_Category using documented thresholds.
    """
    df = weather_df.copy()
    report: dict[str, Any] = {
        "initial_rows": len(df),
        "missing_before": df.isna().sum().to_dict(),
        "heavy_rain_threshold_mm": heavy_rain_threshold_mm,
        "high_wind_threshold_kmh": high_wind_threshold_kmh,
        "impute_missing_rain_as_zero": impute_missing_rain_as_zero,
    }

    # Step W1: Drop missing keys before converting to str, normalize Date, deduplicate
    df = df.dropna(subset=["Location_ID", "Date"]).copy()
    df["Location_ID"] = df["Location_ID"].astype(str).str.strip().str.upper()
    df = df[df["Location_ID"] != ""].copy()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce").dt.normalize()
    df = df.dropna(subset=["Location_ID", "Date"]).copy()

    before_dedup = len(df)
    df = df.drop_duplicates(subset=["Location_ID", "Date"], keep="first").copy()
    report["duplicates_removed"] = before_dedup - len(df)

    # Step W2: Coerce numeric fields, enforce physical bounds, handle missing values
    numeric_cols = [
        "Temperature_Celsius",
        "Rainfall_mm",
        "Relative_Humidity_Percent",
        "Wind_Speed_kmh",
    ]
    for col in numeric_cols:
        if col not in df.columns:
            df[col] = np.nan
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df.loc[df["Rainfall_mm"] < 0, "Rainfall_mm"] = np.nan
    if impute_missing_rain_as_zero:
        df["Rainfall_mm"] = df["Rainfall_mm"].fillna(0.0)

    df.loc[df["Wind_Speed_kmh"] < 0, "Wind_Speed_kmh"] = np.nan

    df.loc[
        (df["Relative_Humidity_Percent"] < 0) | (df["Relative_Humidity_Percent"] > 100),
        "Relative_Humidity_Percent",
    ] = np.nan

    for col in ["Temperature_Celsius", "Relative_Humidity_Percent", "Wind_Speed_kmh"]:
        if col in df.columns and df[col].isna().any():
            median_val = df.groupby("Location_ID")[col].transform("median")
            df[col] = df[col].fillna(median_val).fillna(df[col].median())

    report["missing_after"] = df.isna().sum().to_dict()

    # Step W3: Feature engineering with documented thresholds
    rain_series = df["Rainfall_mm"].fillna(0.0)
    wind_series = df["Wind_Speed_kmh"].fillna(0.0)

    df["Heavy_Rain_Flag"] = (rain_series >= heavy_rain_threshold_mm).astype(int)
    df["High_Wind_Flag"] = (wind_series >= high_wind_threshold_kmh).astype(int)

    def _categorize_weather(row: pd.Series) -> str:
        rain_val = row["Rainfall_mm"] if pd.notna(row["Rainfall_mm"]) else 0.0
        wind_val = row["Wind_Speed_kmh"] if pd.notna(row["Wind_Speed_kmh"]) else 0.0
        temp_val = row["Temperature_Celsius"] if pd.notna(row["Temperature_Celsius"]) else 0.0

        if row["Heavy_Rain_Flag"] == 1:
            return "Heavy Rain"
        if rain_val > 0.0:
            return "Light/Moderate Rain"
        if row["High_Wind_Flag"] == 1 or wind_val >= high_wind_threshold_kmh:
            return "Windy Dry"
        if temp_val <= 0.0:
            return "Freezing Dry"
        return "Mild/Cool Dry"

    df["Weather_Category"] = df.apply(_categorize_weather, axis=1)
    report["final_rows"] = len(df)
    report["heavy_rain_days"] = int(df["Heavy_Rain_Flag"].sum())
    report["high_wind_days"] = int(df["High_Wind_Flag"].sum())

    return df.reset_index(drop=True), report


def transform_mobility_data(
    trips_df: pd.DataFrame,
    locations_df: pd.DataFrame,
    stations_df: pd.DataFrame | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame | None, dict[str, Any]]:
    """
    Clean and engineer features on mobility trips, locations, and optional stations:
    1. Drop missing Location_ID/timestamps before string cast, deduplicate, filter invalid durations.
    2. Engineer Hour, Day_of_Week, Is_Weekend, Time_Of_Day, and Trip_Duration_Minutes.
    3. Normalize 'Not provided in source' placeholders to 'Unknown'.
    """
    trips = trips_df.copy()
    locs = locations_df.copy()
    stations = stations_df.copy() if stations_df is not None else None

    report: dict[str, Any] = {
        "initial_trips_rows": len(trips),
        "missing_trips_before": trips.isna().sum().to_dict(),
    }

    # Step M1: Drop missing IDs/timestamps before converting Location_ID to string
    trips = trips.dropna(subset=["Trip_Timestamp", "Location_ID"]).copy()
    trips["Location_ID"] = trips["Location_ID"].astype(str).str.strip().str.upper()
    trips = trips[trips["Location_ID"] != ""].copy()

    trips["Trip_Timestamp"] = pd.to_datetime(trips["Trip_Timestamp"], errors="coerce")
    trips["Date"] = trips["Trip_Timestamp"].dt.normalize()
    trips = trips.dropna(subset=["Trip_Timestamp", "Date", "Location_ID"]).copy()

    if "Trip_ID" in trips.columns:
        before_dedup = len(trips)
        trips = trips.drop_duplicates(subset=["Trip_ID"], keep="first").copy()
    else:
        before_dedup = len(trips)
        trips = trips.drop_duplicates().copy()
    report["duplicate_trips_removed"] = before_dedup - len(trips)

    if "End_Timestamp" in trips.columns:
        trips["End_Timestamp"] = pd.to_datetime(trips["End_Timestamp"], errors="coerce")
        duration_sec = (trips["End_Timestamp"] - trips["Trip_Timestamp"]).dt.total_seconds()
        valid_duration = duration_sec.isna() | duration_sec.between(30, 86400)
        removed_invalid_dur = int((~valid_duration).sum())
        trips = trips.loc[valid_duration].copy()
        trips["Trip_Duration_Minutes"] = duration_sec.loc[valid_duration] / 60.0
        report["invalid_duration_trips_removed"] = removed_invalid_dur
    else:
        trips["Trip_Duration_Minutes"] = np.nan

    if "Trip_Count" not in trips.columns:
        trips["Trip_Count"] = 1
    else:
        trips["Trip_Count"] = pd.to_numeric(trips["Trip_Count"], errors="coerce")
    trips = trips.dropna(subset=["Trip_Count"]).copy()
    trips = trips.loc[trips["Trip_Count"] > 0].copy()

    # Step M2: Temporal feature engineering
    trips["Hour"] = trips["Trip_Timestamp"].dt.hour.astype(int)
    trips["Day_of_Week"] = trips["Trip_Timestamp"].dt.day_name()
    trips["Day_Of_Week_Num"] = trips["Trip_Timestamp"].dt.day_of_week.astype(int)
    trips["Is_Weekend"] = trips["Day_Of_Week_Num"].isin([5, 6]).astype(int)

    def _time_bucket(hour: int) -> str:
        if 5 <= hour < 12:
            return "Morning"
        if 12 <= hour < 17:
            return "Afternoon"
        if 17 <= hour < 22:
            return "Evening"
        return "Night"

    trips["Time_Of_Day"] = trips["Hour"].apply(_time_bucket)

    # Step M3: Normalize placeholder strings in locations & stations
    locs = locs.dropna(subset=["Location_ID"]).copy()
    locs["Location_ID"] = locs["Location_ID"].astype(str).str.strip().str.upper()
    locs = locs[locs["Location_ID"] != ""].copy()

    for col in locs.select_dtypes(include=["object", "string"]).columns:
        locs[col] = locs[col].replace({"Not provided in source": "Unknown", "": "Unknown"})

    if stations is not None:
        stations = stations.copy()
        for col in stations.select_dtypes(include=["object", "string"]).columns:
            stations[col] = stations[col].replace({"Not provided in source": "Unknown", "": "Unknown"})
        stations = stations.reset_index(drop=True)

    report["final_trips_rows"] = len(trips)
    report["weekend_trips_count"] = int(trips["Is_Weekend"].sum())
    return trips.reset_index(drop=True), locs.reset_index(drop=True), stations, report


def join_mobility_and_weather(
    trips_df: pd.DataFrame,
    weather_df: pd.DataFrame,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """
    Left-join cleaned mobility trips with daily weather on (Location_ID, Date)
    and document join coverage and limitations.
    """
    merged = pd.merge(
        trips_df,
        weather_df,
        on=["Location_ID", "Date"],
        how="left",
        suffixes=("_Trip", "_Weather"),
    )

    matched_rows = (
        int(merged["Temperature_Celsius"].notna().sum())
        if "Temperature_Celsius" in merged.columns
        else 0
    )
    total_rows = len(merged)

    join_report = {
        "total_merged_rows": total_rows,
        "matched_weather_rows": matched_rows,
        "unmatched_weather_rows": total_rows - matched_rows,
        "match_rate_pct": round((matched_rows / total_rows) * 100, 2) if total_rows else 0.0,
        "join_limitations": (
            "1) Daily weather is joined to timestamped trips on (Location_ID, Date), aggregating intra-day conditions. "
            "2) Sample trips are mapped to NYC, so Jersey City and Hoboken weather rows have no matching trips in this sample. "
            "3) Missing daily rainfall was imputed as 0.0 mm under the assumption of no recorded precipitation. "
            "4) Trips represent a 10,000-row sample out of 2,123,704 monthly trips."
        ),
    }
    return merged, join_report


def get_transformation_explanations() -> list[dict[str, str]]:
    """Return documented explanations and assumptions for all transformation steps."""
    return [
        {
            "step": "Weather 1 - Key/Date Normalization & Deduplication",
            "reason": "Drops missing Location_ID/Date before string conversion to avoid 'NAN' strings, normalizes dates, and removes duplicate location-date rows.",
        },
        {
            "step": "Weather 2 - Range Validation & Missing Value Imputation",
            "reason": "Removes negative rainfall/wind or out-of-range humidity, imputes missing rainfall as 0.0 mm (documented no-rain assumption), and fills remaining metrics by location median.",
        },
        {
            "step": "Weather 3 - Weather Flags & Categories",
            "reason": "Adds Heavy_Rain_Flag (>= 10.0 mm/day) and High_Wind_Flag (>= 35.0 km/h) plus Weather_Category to analyze cycling behavior under adverse weather.",
        },
        {
            "step": "Mobility 1 - Key Cleaning, Deduplication & Duration Filtering",
            "reason": "Drops missing Location_ID/timestamps before string cast, removes duplicate trips, filters durations outside [30s, 24h] while preserving missing durations, and keeps positive trip counts.",
        },
        {
            "step": "Mobility 2 - Temporal Feature Engineering",
            "reason": "Extracts Hour, Day_of_Week, Is_Weekend, and Time_Of_Day from Trip_Timestamp to distinguish commute and off-peak cycling patterns.",
        },
        {
            "step": "Mobility 3 - Placeholder Standardization",
            "reason": "Replaces 'Not provided in source' with 'Unknown' in location/station text fields for consistent grouping and SQL reporting.",
        },
    ]


def run_transformations(
    save_processed: bool = True,
    output_dir: str | Path = DEFAULT_PROCESSED_DIR,
    use_weather_api: bool = True,
) -> dict[str, Any]:
    """
    Run extraction -> transformation -> join -> optional export to data/processed/.

    The API is the default so that this path matches the notebook and the DAG. The weather
    CSV is an offline backup whose Rainfall_mm includes melted snow (see load_weather_data).
    """
    extracted = run_extraction(use_weather_api=use_weather_api, default_transport_mode="Bicycle Share")

    weather_clean, weather_report = transform_weather_data(extracted["weather_data"])
    trips_clean, locs_clean, stations_clean, mobility_report = transform_mobility_data(
        trips_df=extracted["mobility_trips"],
        locations_df=extracted["mobility_locations"],
        stations_df=extracted["mobility_stations"],
    )
    trips_weather_joined, join_report = join_mobility_and_weather(trips_clean, weather_clean)

    if save_processed:
        out_path = Path(output_dir)
        out_path.mkdir(parents=True, exist_ok=True)
        weather_clean.to_csv(out_path / "weather_clean.csv", index=False)
        trips_clean.to_csv(out_path / "mobility_trips_clean.csv", index=False)
        locs_clean.to_csv(out_path / "mobility_locations_clean.csv", index=False)
        if stations_clean is not None:
            stations_clean.to_csv(out_path / "mobility_stations_clean.csv", index=False)
        trips_weather_joined.to_csv(out_path / "trips_weather_joined.csv", index=False)

    return {
        "weather_clean": weather_clean,
        "trips_clean": trips_clean,
        "locations_clean": locs_clean,
        "stations_clean": stations_clean,
        "trips_weather_joined": trips_weather_joined,
        "reports": {
            "weather": weather_report,
            "mobility": mobility_report,
            "join": join_report,
        },
    }


if __name__ == "__main__":
    results = run_transformations(save_processed=True)
    print("=== Transformation Summary ===")
    print("Weather report:", results["reports"]["weather"])
    print("Mobility report:", results["reports"]["mobility"])
    print("Join report:", results["reports"]["join"])
    print("Joined shape:", results["trips_weather_joined"].shape)
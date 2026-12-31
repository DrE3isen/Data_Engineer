from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.engine import URL, Engine
from sqlalchemy.exc import SQLAlchemyError

from src.transform import DEFAULT_PROCESSED_DIR, run_transformations

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"


def load_env_file(env_path: Path = ENV_FILE) -> None:
    """Load simple KEY=VALUE pairs from .env into os.environ without overwriting existing vars."""
    try:
        from dotenv import load_dotenv  # type: ignore

        if env_path.exists():
            load_dotenv(dotenv_path=env_path, override=False)
            return
    except ImportError:
        pass

    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


def get_db_engine(env_path: Path = ENV_FILE) -> Engine:
    """Create a SQLAlchemy PostgreSQL engine using environment variables from .env."""
    load_env_file(env_path)

    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    db_name = os.getenv("DB_NAME", "CityPulse_Warehouse")
    user = os.getenv("DB_USER", "postgres")
    password = os.getenv("DB_PASSWORD", "")

    if not password:
        raise ValueError("DB_PASSWORD is missing. Please set it in .env or environment variables.")

    # URL.create escapes special characters (such as @ or /) in the password
    url = URL.create("postgresql+psycopg2", username=user, password=password,
                     host=host, port=int(port), database=db_name)
    return create_engine(url, future=True)


def _load_processed_datasets(processed_dir: Path = DEFAULT_PROCESSED_DIR) -> dict[str, pd.DataFrame]:
    """Load cleaned CSVs from data/processed/, running transformations first if missing."""
    required_files = {
        "weather": processed_dir / "weather_clean.csv",
        "trips": processed_dir / "mobility_trips_clean.csv",
        "locations": processed_dir / "mobility_locations_clean.csv",
        "stations": processed_dir / "mobility_stations_clean.csv",
    }

    if not all(path.exists() for path in required_files.values()):
        results = run_transformations(save_processed=True, output_dir=processed_dir)
        data = {
            "weather": results["weather_clean"],
            "trips": results["trips_clean"],
            "locations": results["locations_clean"],
        }
        if results.get("stations_clean") is not None:
            data["stations"] = results["stations_clean"]
        return data

    # Identifiers are read as text so that station IDs keep their trailing zeros
    id_types = {"Trip_ID": str, "Start_Station_ID": str, "end_station_id": str, "Station_ID": str}
    loaded = {
        "weather": pd.read_csv(required_files["weather"]),
        "trips": pd.read_csv(required_files["trips"], dtype=id_types),
        "locations": pd.read_csv(required_files["locations"]),
        "stations": pd.read_csv(required_files["stations"], dtype=id_types),
    }
    return loaded


def _insert_ignore_conflicts(
    engine: Engine,
    table_name: str,
    records: list[dict[str, Any]],
    conflict_elements: list[str] | str,
    chunk_size: int = 1000,
    update: bool = False,
) -> int:
    """Insert records with ON CONFLICT DO NOTHING, or DO UPDATE when update=True."""
    if not records:
        return 0

    from sqlalchemy import MetaData, Table

    metadata = MetaData()
    table = Table(table_name, metadata, autoload_with=engine)

    inserted_total = 0
    with engine.begin() as conn:
        for start in range(0, len(records), chunk_size):
            batch = records[start : start + chunk_size]
            stmt = pg_insert(table).values(batch)
            if update:  # upsert: refresh corrected values on rerun
                stmt = stmt.on_conflict_do_update(
                    index_elements=conflict_elements,
                    set_={k: stmt.excluded[k] for k in batch[0] if k not in conflict_elements},
                )
            else:
                stmt = stmt.on_conflict_do_nothing(index_elements=conflict_elements)
            result = conn.execute(stmt)
            if result.rowcount and result.rowcount > 0:
                inserted_total += result.rowcount

    return inserted_total


def load_locations(engine: Engine, locations_df: pd.DataFrame, weather_df: pd.DataFrame) -> int:
    """Ensure all location_ids from locations_df and weather_df exist in dim_locations."""
    loc_rows: dict[str, dict[str, Any]] = {}

    default_meta = {
        "NYC": ("New York City", "New York City", "Bicycle Share"),
        "JERSEY_CITY": ("Jersey City", None, "Weather Only"),
        "HOBOKEN": ("Hoboken", None, "Weather Only"),
    }

    if not locations_df.empty:
        for _, row in locations_df.iterrows():
            loc_id = str(row.get("Location_ID", "")).strip().upper()
            if not loc_id:
                continue
            loc_name = str(row.get("Location_Name") or default_meta.get(loc_id, (loc_id,))[0]).strip()
            area = row.get("Area_or_District")
            area_clean = None if pd.isna(area) or str(area).strip() == "" else str(area).strip()
            mode = str(row.get("Transport_Mode") or default_meta.get(loc_id, ("", "", "Bicycle Share"))[2]).strip()

            loc_rows[loc_id] = {
                "location_id": loc_id,
                "location_name": loc_name,
                "area_or_district": area_clean,
                "transport_mode": mode,
            }

    if not weather_df.empty and "Location_ID" in weather_df.columns:
        for raw_id in weather_df["Location_ID"].dropna().unique():
            loc_id = str(raw_id).strip().upper()
            if loc_id and loc_id not in loc_rows:
                meta = default_meta.get(loc_id, (loc_id, None, "Weather Only"))
                loc_rows[loc_id] = {
                    "location_id": loc_id,
                    "location_name": meta[0],
                    "area_or_district": meta[1],
                    "transport_mode": meta[2],
                }

    return _insert_ignore_conflicts(
        engine=engine,
        table_name="dim_locations",
        records=list(loc_rows.values()),
        conflict_elements=["location_id"],
    )


def load_weather(engine: Engine, weather_df: pd.DataFrame) -> int:
    """Load cleaned daily weather rows into fact_weather_daily."""
    if weather_df.empty:
        return 0

    df = weather_df.copy()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce").dt.date

    records: list[dict[str, Any]] = []
    for _, row in df.iterrows():
        loc_id = str(row["Location_ID"]).strip().upper()
        dt_val = row["Date"]
        if not loc_id or pd.isna(dt_val):
            continue

        records.append(
            {
                "location_id": loc_id,
                "location_name": None if pd.isna(row.get("Location_Name")) else str(row.get("Location_Name")).strip(),
                "country": None if pd.isna(row.get("Country")) else str(row.get("Country")).strip(),
                "date": dt_val,
                "temperature_celsius": None if pd.isna(row.get("Temperature_Celsius")) else float(row.get("Temperature_Celsius")),
                "rainfall_mm": None if pd.isna(row.get("Rainfall_mm")) else float(row.get("Rainfall_mm")),
                "relative_humidity_percent": (
                    None if pd.isna(row.get("Relative_Humidity_Percent")) else float(row.get("Relative_Humidity_Percent"))
                ),
                "wind_speed_kmh": None if pd.isna(row.get("Wind_Speed_kmh")) else float(row.get("Wind_Speed_kmh")),
                "heavy_rain_flag": int(row.get("Heavy_Rain_Flag", 0)),
                "high_wind_flag": int(row.get("High_Wind_Flag", 0)),
                "weather_category": None if pd.isna(row.get("Weather_Category")) else str(row.get("Weather_Category")).strip(),
            }
        )

    return _insert_ignore_conflicts(
        engine=engine,
        table_name="fact_weather_daily",
        records=records,
        conflict_elements=["location_id", "date"],
        update=True,
    )


def load_stations(engine: Engine, stations_df: pd.DataFrame | None) -> int:
    """Load cleaned stations into dim_stations."""
    if stations_df is None or stations_df.empty:
        return 0

    id_col = "Station_ID" if "Station_ID" in stations_df.columns else "station_id"
    name_col = "Station_Name" if "Station_Name" in stations_df.columns else "station_name"
    city_col = "City_ID" if "City_ID" in stations_df.columns else "city_id"
    area_col = "Area_or_District" if "Area_or_District" in stations_df.columns else "area_or_district"
    mode_col = "Transport_Mode" if "Transport_Mode" in stations_df.columns else "transport_mode"
    lat_col = "Latitude" if "Latitude" in stations_df.columns else "latitude"
    lng_col = "Longitude" if "Longitude" in stations_df.columns else "longitude"

    records: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    for _, row in stations_df.iterrows():
        raw_id = row.get(id_col)
        if pd.isna(raw_id):
            continue
        station_id = str(raw_id).strip()
        if not station_id or station_id in seen_ids:
            continue
        seen_ids.add(station_id)

        records.append(
            {
                "station_id": station_id,
                "station_name": None if pd.isna(row.get(name_col)) else str(row.get(name_col)).strip(),
                "city_id": None if pd.isna(row.get(city_col)) else str(row.get(city_col)).strip().upper(),
                "area_or_district": None if pd.isna(row.get(area_col)) else str(row.get(area_col)).strip(),
                "transport_mode": (
                    "Bicycle Share" if pd.isna(row.get(mode_col)) else str(row.get(mode_col)).strip()
                ),
                "latitude": None if pd.isna(row.get(lat_col)) else float(row.get(lat_col)),
                "longitude": None if pd.isna(row.get(lng_col)) else float(row.get(lng_col)),
            }
        )

    return _insert_ignore_conflicts(
        engine=engine,
        table_name="dim_stations",
        records=records,
        conflict_elements=["station_id"],
    )


def load_trips(engine: Engine, trips_df: pd.DataFrame) -> int:
    """Load cleaned mobility trips into fact_mobility_trips."""
    if trips_df.empty:
        return 0

    df = trips_df.copy()
    df["Trip_Timestamp"] = pd.to_datetime(df["Trip_Timestamp"], errors="coerce")
    if "End_Timestamp" in df.columns:
        df["End_Timestamp"] = pd.to_datetime(df["End_Timestamp"], errors="coerce")
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce").dt.date

    records: list[dict[str, Any]] = []
    seen_trip_ids: set[str] = set()

    for idx, row in df.iterrows():
        raw_trip_id = row.get("Trip_ID")
        trip_id = (
            f"TRIP_{idx}"
            if pd.isna(raw_trip_id) or str(raw_trip_id).strip() == ""
            else str(raw_trip_id).strip()
        )
        if trip_id in seen_trip_ids:
            continue
        seen_trip_ids.add(trip_id)

        ts_start = row.get("Trip_Timestamp")
        dt_val = row.get("Date")
        loc_id = str(row.get("Location_ID", "")).strip().upper()
        if pd.isna(ts_start) or pd.isna(dt_val) or not loc_id:
            continue

        ts_end = row.get("End_Timestamp") if "End_Timestamp" in df.columns else None

        records.append(
            {
                "trip_id": trip_id,
                "trip_timestamp": ts_start.to_pydatetime(),
                "end_timestamp": None if pd.isna(ts_end) else ts_end.to_pydatetime(),
                "date": dt_val,
                "location_id": loc_id,
                "location_name": None if pd.isna(row.get("Location_Name")) else str(row.get("Location_Name")).strip(),
                "start_station_id": None if pd.isna(row.get("Start_Station_ID")) else str(row.get("Start_Station_ID")).strip(),
                "start_station_name": (
                    None if pd.isna(row.get("Start_Station_Name")) else str(row.get("Start_Station_Name")).strip()
                ),
                "end_station_id": None if pd.isna(row.get("end_station_id")) else str(row.get("end_station_id")).strip(),
                "end_station_name": None if pd.isna(row.get("end_station_name")) else str(row.get("end_station_name")).strip(),
                "trip_count": int(row.get("Trip_Count", 1)),
                "transport_mode": (
                    "Bicycle Share" if pd.isna(row.get("Transport_Mode")) else str(row.get("Transport_Mode")).strip()
                ),
                "rideable_type": None if pd.isna(row.get("Rideable_Type")) else str(row.get("Rideable_Type")).strip(),
                "member_type": None if pd.isna(row.get("Member_Type")) else str(row.get("Member_Type")).strip(),
                "start_lat": None if pd.isna(row.get("start_lat")) else float(row.get("start_lat")),
                "start_lng": None if pd.isna(row.get("start_lng")) else float(row.get("start_lng")),
                "trip_duration_minutes": (
                    None if pd.isna(row.get("Trip_Duration_Minutes")) else float(row.get("Trip_Duration_Minutes"))
                ),
                "hour": None if pd.isna(row.get("Hour")) else int(row.get("Hour")),
                "day_of_week": None if pd.isna(row.get("Day_of_Week")) else str(row.get("Day_of_Week")).strip(),
                "day_of_week_num": None if pd.isna(row.get("Day_Of_Week_Num")) else int(row.get("Day_Of_Week_Num")),
                "is_weekend": None if pd.isna(row.get("Is_Weekend")) else int(row.get("Is_Weekend")),
                "time_of_day": None if pd.isna(row.get("Time_Of_Day")) else str(row.get("Time_Of_Day")).strip(),
            }
        )

    return _insert_ignore_conflicts(
        engine=engine,
        table_name="fact_mobility_trips",
        records=records,
        conflict_elements=["trip_id"],
    )


def get_table_counts(engine: Engine) -> dict[str, int]:
    """Query row counts across all four warehouse tables."""
    tables = [
        "dim_locations",
        "fact_weather_daily",
        "dim_stations",
        "fact_mobility_trips",
    ]
    counts: dict[str, int] = {}
    with engine.connect() as conn:
        for tbl in tables:
            val = conn.execute(text(f"SELECT COUNT(*) FROM {tbl}")).scalar_one()
            counts[tbl] = int(val)
    return counts


def run_load(processed_dir: str | Path = DEFAULT_PROCESSED_DIR) -> dict[str, Any]:
    """Load transformed CityPulse datasets into PostgreSQL warehouse and return summary."""
    engine = get_db_engine()
    datasets = _load_processed_datasets(Path(processed_dir))

    inserted = {
        "dim_locations": load_locations(engine, datasets["locations"], datasets["weather"]),
        "fact_weather_daily": load_weather(engine, datasets["weather"]),
        "dim_stations": load_stations(engine, datasets.get("stations")),
        "fact_mobility_trips": load_trips(engine, datasets["trips"]),
    }
    counts = get_table_counts(engine)

    return {
        "inserted_rows": inserted,
        "total_table_counts": counts,
    }


if __name__ == "__main__":
    try:
        summary = run_load()
        print("=== Load Summary ===")
        print("Inserted rows (new):", summary["inserted_rows"])
        print("Total table counts:", summary["total_table_counts"])
    except SQLAlchemyError as exc:
        print("Database error during load:", exc)
        raise
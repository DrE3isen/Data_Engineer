"""Task functions used by the Airflow DAG (data is passed between tasks through files)."""
import time
from pathlib import Path

import pandas as pd
from sqlalchemy import text

from src.analytics import run_analytics
from src.extract import fetch_weather_from_api, load_mobility_data
from src.load import get_db_engine, run_load
from src.prediction import MODEL_FILE, build_hourly_dataset, train_model
from src.quality import check_trips, check_weather, raise_alert
from src.transform import (DEFAULT_PROCESSED_DIR, join_mobility_and_weather,
                           transform_mobility_data, transform_weather_data)

ROOT = Path(__file__).resolve().parent.parent
INTERIM = ROOT / "data" / "interim"
REPORTS = ROOT / "reports" / "supporting_results"
DEMAND_ALERT_QUANTILE = 0.99  # alert when an hour exceeds the 99th percentile


def extract_weather():
    INTERIM.mkdir(parents=True, exist_ok=True)
    weather = fetch_weather_from_api()
    weather.to_pickle(INTERIM / "weather.pkl")
    return len(weather)


def extract_mobility():
    INTERIM.mkdir(parents=True, exist_ok=True)
    for name, df in zip(("trips", "locations", "stations"), load_mobility_data()):
        if df is not None:
            df.to_pickle(INTERIM / f"{name}.pkl")


def transform_and_validate(inject_bad_data=False):
    weather = pd.read_pickle(INTERIM / "weather.pkl")
    if inject_bad_data:  # demonstration only
        weather.loc[weather.index[0], "Relative_Humidity_Percent"] = 150
    check_weather(weather)  # validate RAW values, before cleaning can hide them
    weather_clean, _ = transform_weather_data(weather)

    stations_file = INTERIM / "stations.pkl"
    stations = pd.read_pickle(stations_file) if stations_file.exists() else None
    trips, locations, stations, _ = transform_mobility_data(
        pd.read_pickle(INTERIM / "trips.pkl"), pd.read_pickle(INTERIM / "locations.pkl"), stations)
    check_trips(trips)

    # Files are written only after every check has passed
    DEFAULT_PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    weather_clean.to_csv(DEFAULT_PROCESSED_DIR / "weather_clean.csv", index=False)
    trips.to_csv(DEFAULT_PROCESSED_DIR / "mobility_trips_clean.csv", index=False)
    locations.to_csv(DEFAULT_PROCESSED_DIR / "mobility_locations_clean.csv", index=False)
    joined, _ = join_mobility_and_weather(trips, weather_clean)
    joined.to_csv(DEFAULT_PROCESSED_DIR / "trips_weather_joined.csv", index=False)
    if stations is None:
        stations = pd.DataFrame(columns=["Station_ID"])
    stations.to_csv(DEFAULT_PROCESSED_DIR / "mobility_stations_clean.csv", index=False)


def create_schema(engine):
    sql = (ROOT / "sql" / "schema.sql").read_text(encoding="utf-8")
    with engine.begin() as conn:
        for statement in sql.split(";"):
            if statement.strip():
                conn.execute(text(statement))


def load_warehouse():
    engine = get_db_engine()
    create_schema(engine)
    summary = run_load()
    # Every source key must exist in the target
    trips = pd.read_csv(DEFAULT_PROCESSED_DIR / "mobility_trips_clean.csv", usecols=["Trip_ID"])
    with engine.connect() as conn:
        target = {row[0] for row in conn.execute(text("SELECT trip_id FROM fact_mobility_trips"))}
    missing = len(set(trips["Trip_ID"].astype(str).str.strip()) - target)
    if missing:
        raise_alert("row_count", f"{missing} source trips are missing from the warehouse")
        raise ValueError("Load validation failed")
    return summary["inserted_rows"]


def generate_insights():
    engine = get_db_engine()
    results = run_analytics(engine)
    REPORTS.mkdir(parents=True, exist_ok=True)
    report = "\n\n".join(f"## {name}\n\n```\n{df.to_string(index=False)}\n```"
                         for name, df in results.items())
    (REPORTS / "insights_report.md").write_text("# CityPulse insights\n\n" + report, encoding="utf-8")

    data = build_hourly_dataset(engine)
    limit = data["trip_count"].quantile(DEMAND_ALERT_QUANTILE)
    peaks = data[data["trip_count"] > limit]
    if not peaks.empty:
        top = peaks.loc[peaks["trip_count"].idxmax()]
        raise_alert("high_demand", f"{len(peaks)} hours above {limit:.0f} trips; "
                                   f"peak {int(top['trip_count'])} at {top['ts']}")


def train_if_due(max_age_days=7):
    """Weekly refresh: retrain only if the model is missing or older than max_age_days."""
    if MODEL_FILE.exists() and time.time() - MODEL_FILE.stat().st_mtime < max_age_days * 86400:
        return "model is fresh, training skipped"
    return train_model(get_db_engine())["metrics"].to_dict()


def run_all():
    """Run every step in DAG order without Airflow."""
    print("extract_weather_data:", extract_weather(), "rows")
    extract_mobility()
    transform_and_validate()
    print("load_warehouse, inserted/updated:", load_warehouse())
    generate_insights()
    print("train_demand_model:", train_if_due())


if __name__ == "__main__":
    run_all()

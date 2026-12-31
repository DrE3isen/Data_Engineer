"""Data-quality checks and simulated alerts."""
import json
import logging
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
ALERT_FILE = ROOT / "reports" / "alerts" / "alerts.jsonl"


class DataQualityError(ValueError):
    pass


def raise_alert(kind, message):
    """Simulated alert: log a warning and append a record to reports/alerts/alerts.jsonl."""
    ALERT_FILE.parent.mkdir(parents=True, exist_ok=True)
    record = {"time": datetime.now(timezone.utc).isoformat(), "type": kind, "message": message}
    with ALERT_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
    logging.warning("ALERT [%s] %s", kind, message)


def _finish(name, problems):
    if problems:
        message = f"{name}: " + "; ".join(problems)
        raise_alert("data_quality", message)
        raise DataQualityError(message)
    return f"{name}: PASS"


def check_weather(df, min_rows=93):
    required = ["Location_ID", "Date", "Temperature_Celsius", "Rainfall_mm",
                "Relative_Humidity_Percent", "Wind_Speed_kmh"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        return _finish("weather", [f"missing columns {missing}"])
    problems = []
    if len(df) < min_rows:
        problems.append(f"row count {len(df)} < {min_rows}")
    if pd.to_datetime(df["Date"], errors="coerce").isna().any():
        problems.append("invalid dates")
    ranges = {"Temperature_Celsius": (-40, 50), "Rainfall_mm": (0, 500),
              "Relative_Humidity_Percent": (0, 100), "Wind_Speed_kmh": (0, 200)}
    for col, (low, high) in ranges.items():
        bad = int((~pd.to_numeric(df[col], errors="coerce").between(low, high)).sum())
        if bad:
            problems.append(f"{bad} values of {col} missing or outside [{low}, {high}]")
    if df.duplicated(["Location_ID", "Date"]).any():
        problems.append("duplicate location-date rows")
    return _finish("weather", problems)


def check_trips(df, start="2025-01-01", end="2025-02-01", min_rows=1):
    required = ["Trip_ID", "Trip_Timestamp", "Location_ID", "Trip_Count"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        return _finish("trips", [f"missing columns {missing}"])
    problems = []
    if len(df) < min_rows:
        problems.append(f"row count {len(df)} < {min_rows}")
    ts = pd.to_datetime(df["Trip_Timestamp"], errors="coerce")
    bad = int((~((ts >= start) & (ts < end))).sum())
    if bad:
        problems.append(f"{bad} timestamps invalid or outside January 2025")
    if df["Location_ID"].isna().any():
        problems.append("missing Location_ID")
    if (pd.to_numeric(df["Trip_Count"], errors="coerce") <= 0).any():
        problems.append("non-positive trip counts")
    if df["Trip_ID"].duplicated().any():
        problems.append("duplicate Trip_ID")
    return _finish("trips", problems)

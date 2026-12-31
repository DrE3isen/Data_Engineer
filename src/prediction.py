"""Task 2.2: next-day hourly demand classification (High / Not High)."""
from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from src.analytics import execute_query

ROOT = Path(__file__).resolve().parent.parent
MODEL_FILE = ROOT / "models" / "demand_model.joblib"

NUMERIC = ["hour", "is_weekend", "lag_24h", "lag_168h", "same_hour_7d_mean",
           "prev_temperature", "prev_rainfall", "prev_humidity", "prev_wind"]
CATEGORICAL = ["day_of_week"]
FEATURES = NUMERIC + CATEGORICAL


def build_hourly_dataset(engine):
    """One row per location and hour. Hours with no trips are kept with trip_count = 0."""
    trips = execute_query(engine, """
        SELECT location_id, date, hour, SUM(trip_count) AS trip_count
        FROM fact_mobility_trips GROUP BY location_id, date, hour""")
    weather = execute_query(engine, """
        SELECT location_id, date, temperature_celsius AS prev_temperature,
               rainfall_mm AS prev_rainfall, relative_humidity_percent AS prev_humidity,
               wind_speed_kmh AS prev_wind
        FROM fact_weather_daily""")

    trips["ts"] = pd.to_datetime(trips["date"]) + pd.to_timedelta(trips["hour"].astype(int), unit="h")
    start = trips["ts"].min().normalize()
    end = trips["ts"].max().normalize() + pd.Timedelta(hours=23)

    frames = []
    for location, group in trips.groupby("location_id"):
        counts = group.set_index("ts")["trip_count"].astype(int)
        counts = counts.reindex(pd.date_range(start, end, freq="h"), fill_value=0)
        frame = pd.DataFrame({"ts": counts.index, "location_id": location, "trip_count": counts.values})
        # History only: every lag is at least 24 hours old
        frame["lag_24h"] = frame["trip_count"].shift(24)
        frame["lag_168h"] = frame["trip_count"].shift(168)
        frame["same_hour_7d_mean"] = frame.groupby(frame["ts"].dt.hour)["trip_count"].transform(
            lambda s: s.shift(1).rolling(7, min_periods=1).mean())
        frames.append(frame)
    data = pd.concat(frames, ignore_index=True)

    data["date"] = data["ts"].dt.normalize()
    data["hour"] = data["ts"].dt.hour
    data["day_of_week"] = data["ts"].dt.day_name()
    data["is_weekend"] = (data["ts"].dt.dayofweek >= 5).astype(int)

    # Shift weather by one day: only yesterday's observations are known at prediction time
    weather["date"] = pd.to_datetime(weather["date"]) + pd.Timedelta(days=1)
    return data.merge(weather, on=["location_id", "date"], how="left").sort_values(["ts", "location_id"])


def train_model(engine, model_file=MODEL_FILE):
    data = build_hourly_dataset(engine)

    # Chronological split: first 80% of days for training, the rest for testing
    days = sorted(data["date"].unique())
    cutoff = days[int(len(days) * 0.8)]
    train, test = data[data["date"] < cutoff], data[data["date"] >= cutoff]

    # Threshold = upper quartile of TRAINING demand only
    threshold = float(train["trip_count"].quantile(0.75))
    y_train = (train["trip_count"] > threshold).astype(int)
    y_test = (test["trip_count"] > threshold).astype(int)

    preprocess = ColumnTransformer([
        ("num", SimpleImputer(strategy="median", keep_empty_features=True), NUMERIC),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
    ])
    model = Pipeline([
        ("preprocess", preprocess),
        ("classifier", RandomForestClassifier(n_estimators=200, min_samples_leaf=5,
                                              class_weight="balanced", random_state=42)),
    ])
    model.fit(train[FEATURES], y_train)

    def scores(pred):
        return {"Accuracy": accuracy_score(y_test, pred),
                "Precision": precision_score(y_test, pred, zero_division=0),
                "Recall": recall_score(y_test, pred, zero_division=0),
                "F1": f1_score(y_test, pred, zero_division=0)}

    pred = model.predict(test[FEATURES])
    # Baseline: same hour one week earlier
    baseline = (test["lag_168h"] > threshold).astype(int)

    model_file = Path(model_file)
    model_file.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": model, "threshold": threshold, "features": FEATURES}, model_file)

    return {
        "threshold": threshold,
        "test_start": str(pd.Timestamp(cutoff).date()),
        "train_rows": len(train), "test_rows": len(test),
        "train_high_share": float(y_train.mean()), "test_high_share": float(y_test.mean()),
        "metrics": pd.DataFrame([scores(pred), scores(baseline)],
                                index=["Random Forest", "Baseline (last week)"]).round(3),
        "confusion": pd.DataFrame(confusion_matrix(y_test, pred, labels=[0, 1]),
                                  index=["Actual Not High", "Actual High"],
                                  columns=["Pred Not High", "Pred High"]),
        "test_features": test[FEATURES],
    }


if __name__ == "__main__":
    from src.load import get_db_engine

    result = train_model(get_db_engine())
    print("Threshold:", result["threshold"])
    print(result["metrics"])
    print(result["confusion"])
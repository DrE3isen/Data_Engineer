"""Airflow DAG: citypulse_mobility_pipeline."""
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

# Default: this file lives in <project>/src/dags. If it is copied to another Airflow
# dags folder, set CITYPULSE_HOME to the project folder.
PROJECT = Path(os.getenv("CITYPULSE_HOME") or Path(__file__).resolve().parents[2])
if str(PROJECT) not in sys.path:
    sys.path.insert(0, str(PROJECT))

try:  # Airflow 3
    from airflow.sdk import dag, get_current_context, task
except ImportError:  # Airflow 2
    from airflow.decorators import dag, task
    from airflow.operators.python import get_current_context


def on_failure(context):
    from src.quality import raise_alert
    raise_alert("task_failure", f"task {context['task_instance'].task_id} failed: {context.get('exception')}")


@dag(
    dag_id="citypulse_mobility_pipeline",
    schedule="@daily",  # daily batch; the source is not streaming
    start_date=datetime(2025, 1, 1),
    catchup=False,
    max_active_runs=1,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=2),
                  "on_failure_callback": on_failure},
    params={"inject_bad_data": False},
)
def citypulse():
    @task
    def extract_weather_data():
        from src.pipeline import extract_weather
        extract_weather()

    @task
    def extract_mobility_data():
        from src.pipeline import extract_mobility
        extract_mobility()

    @task(retries=0)  # bad data does not fix itself on retry
    def transform_and_validate_data():
        from src.pipeline import transform_and_validate
        transform_and_validate(get_current_context()["params"]["inject_bad_data"])

    @task
    def load_warehouse():
        from src.pipeline import load_warehouse as run
        run()

    @task
    def generate_mobility_insights():
        from src.pipeline import generate_insights
        generate_insights()

    @task
    def train_demand_model():
        from src.pipeline import train_if_due
        print(train_if_due())

    transformed = transform_and_validate_data()
    [extract_weather_data(), extract_mobility_data()] >> transformed
    loaded = load_warehouse()
    transformed >> loaded >> [generate_mobility_insights(), train_demand_model()]


citypulse()
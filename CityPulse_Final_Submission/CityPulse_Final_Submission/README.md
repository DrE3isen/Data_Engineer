# CityPulse: Urban Mobility Data Engineering Pipeline

CityPulse combines Citi Bike trip records with historical weather, stores them in a PostgreSQL warehouse, answers three mobility questions in SQL, predicts high-demand hours for the next day, and runs the whole workflow with Apache Airflow.

Course: Data Engineering and Analytics (2010042211), The Hashemite University.

| Team member | Student ID |
|---|---|
| Motaz Salih Ayoub | 2338188 |
| AbdelRahman Takrouri | 2332712 |
| AbdelRahman Qais | 2330296 |
| Ahmad Moyad Hishky | 2330648 |

## 1. Project structure

```text
CityPulse_Final_Submission/
├── CityPulse_Project_Report.pdf      Final report
├── notebooks/
│   └── Team_2338188_2332712_2330296_2330648.ipynb   Main notebook, with outputs
├── src/
│   ├── extract.py                    Weather API and mobility CSV ingestion
│   ├── transform.py                  Cleaning, features, weather join
│   ├── quality.py                    Data-quality checks and alerts
│   ├── load.py                       Idempotent PostgreSQL loading
│   ├── analytics.py                  The three SQL queries
│   ├── prediction.py                 High / Not High demand model
│   ├── pipeline.py                   Task functions shared by the notebook and the DAG
│   └── dags/citypulse_dag.py         Airflow DAG: citypulse_mobility_pipeline
├── sql/                              schema.sql, analytics.sql, validation.sql
├── data/raw/                         Input files
├── data/processed/                   Cleaned data (generated)
├── models/demand_model.joblib        Trained model (generated)
├── reports/figures/                  Airflow screenshots and charts
├── reports/alerts/alerts.jsonl       Simulated alerts
├── reports/supporting_results/       Query results, metrics, load validation
├── docs/Project_Requirements.pdf     Assignment brief
├── .env.example                      Template for database settings
└── requirements.txt
```

## 2. Data sources

| Data | Source | Period |
|---|---|---|
| Trips, stations | [Citi Bike system data](https://citibikenyc.com/system-data), 10,000-trip sample | January 2025 |
| Weather | [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api) for New York City, Jersey City and Hoboken | 2025-01-01 to 2025-01-31 |

The pipeline reads weather from the API and needs an internet connection. `data/raw/weather_data_jan_2025.csv` is an offline backup. Its rainfall column includes melted snow, so it gives 9 rainy days instead of the 4 reported here.

## 3. Prerequisites

- Python 3.12
- PostgreSQL (tested with 16 and 17)
- For Airflow: Linux, macOS or WSL on Windows

## 4. Setup

Run every command from the project folder (the one that contains `requirements.txt`).

**Create the environment, Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Create the environment, Linux, macOS or WSL**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

**Create the database** in `psql` or the pgAdmin Query Tool:

```sql
CREATE DATABASE "CityPulse_Warehouse";
```

**Add your database settings.** Copy `.env.example` to `.env` and fill in the values. Do not submit or commit `.env`.

| Variable | Meaning | Default |
|---|---|---|
| `DB_HOST` | Server address | `localhost` |
| `DB_PORT` | Server port | `5432` |
| `DB_NAME` | Database name | `CityPulse_Warehouse` |
| `DB_USER` | User name | `postgres` |
| `DB_PASSWORD` | Password | none, required |

The pipeline creates the tables from `sql/schema.sql`.

## 5. Run the project

**Notebook (recommended)**

```bash
jupyter notebook notebooks/Team_2338188_2332712_2330296_2330648.ipynb
```

Choose **Run All Cells**. The `%%writefile` cells rewrite the files in `src/` and `sql/schema.sql` with the same code, so the notebook and the modules stay identical.

**Full pipeline without Airflow**

```bash
python -m src.pipeline
```

After the pipeline has run once, single steps also work: `python -m src.transform`, `python -m src.load`, `python -m src.analytics` and `python -m src.prediction`.

**Check the warehouse with SQL**

```bash
psql -U postgres -d CityPulse_Warehouse -f sql/validation.sql
psql -U postgres -d CityPulse_Warehouse -f sql/analytics.sql
```

## 6. Run with Apache Airflow

The DAG was tested with Airflow 2.10.5 and 3.4.1 on Python 3.12. Use a separate environment, because Airflow pins its own package versions.

```bash
python3.12 -m venv ~/airflow-venv
source ~/airflow-venv/bin/activate
AIRFLOW_VERSION=2.10.5
pip install "apache-airflow==${AIRFLOW_VERSION}" pandas scikit-learn joblib psycopg2-binary python-dotenv requests SQLAlchemy \
  --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-3.12.txt"

export AIRFLOW_HOME=~/airflow
export AIRFLOW__CORE__LOAD_EXAMPLES=False
export AIRFLOW__CORE__DAGS_FOLDER="$(pwd)/src/dags"
airflow standalone
```

Open http://localhost:8080, sign in with the account that `airflow standalone` prints, and trigger `citypulse_mobility_pipeline`.

- **One run without the UI:** `airflow db migrate`, then `airflow dags test citypulse_mobility_pipeline 2025-02-01`.
- **Failure demonstration:** trigger the DAG with the configuration `{"inject_bad_data": true}`. Validation fails and the later tasks do not run.
- **DAG copied to another folder:** set `CITYPULSE_HOME` to the project folder.
- **PostgreSQL on Windows, Airflow in WSL or Docker:** `localhost` may not reach the Windows server. Set `DB_HOST` to the Windows host address (`host.docker.internal` in Docker) and allow the connection in PostgreSQL.

```text
extract_weather_data  ─┐
                       ├─> transform_and_validate_data ─> load_warehouse ─┬─> generate_mobility_insights
extract_mobility_data ─┘                                                  └─> train_demand_model
```

## 7. Expected results

| Output | Value |
|---|---|
| `dim_locations`, `fact_weather_daily`, `dim_stations`, `fact_mobility_trips` | 3, 93, 1,636 and 9,999 rows |
| Busiest hour | 17:00, 906 trips |
| Average daily trips, non-rainy and rainy | 331.11 and 264.75 |
| Average daily trips, weekday and weekend | 338.70 and 276.13 |
| Random Forest accuracy, precision, recall, F1 | 0.762, 0.603, 0.759, 0.672 |

Running the load again leaves the row counts unchanged. The model is retrained only when the saved file is missing or more than 7 days old.
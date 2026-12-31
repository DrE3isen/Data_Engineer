"""
CityPulse - SQL Analytics Module

Task 2.1:
1. Highest mobility demand by location and hour.
2. Mobility demand on rainy and non-rainy days.
3. Weekday vs weekend demand by district.
"""

import pandas as pd
from src.load import get_db_engine
from sqlalchemy import text


# ============================================================
# QUERY 1: Highest demand by location and hour
# ============================================================

QUERY_1 = """
SELECT
    l.location_name AS location,
    t.hour,
    SUM(t.trip_count) AS total_trips

FROM fact_mobility_trips AS t

JOIN dim_locations AS l
    ON t.location_id = l.location_id

WHERE t.hour IS NOT NULL

GROUP BY
    l.location_name,
    t.hour

ORDER BY
    total_trips DESC

LIMIT 10;
"""


# ============================================================
# QUERY 2: Rainy vs non-rainy demand
# ============================================================

QUERY_2 = """

WITH daily_demand AS (

    SELECT
        t.location_id,
        t.date,
        SUM(t.trip_count) AS daily_trips,
        w.rainfall_mm

    FROM fact_mobility_trips t

    JOIN fact_weather_daily w
        ON t.location_id = w.location_id
        AND t.date = w.date

    GROUP BY
        t.location_id,
        t.date,
        w.rainfall_mm
)

SELECT
    CASE
        WHEN rainfall_mm > 0 THEN 'Rainy'
        ELSE 'Non-Rainy'
    END AS weather_condition,

    COUNT(*) AS location_days,

    SUM(daily_trips) AS total_trips,

    ROUND(AVG(daily_trips), 2) AS average_daily_trips

FROM daily_demand

GROUP BY
    CASE
        WHEN rainfall_mm > 0 THEN 'Rainy'
        ELSE 'Non-Rainy'
    END

ORDER BY average_daily_trips DESC;

"""


# ============================================================
# QUERY 3: Weekday vs weekend demand
# ============================================================

QUERY_3 = """
SELECT
    COALESCE(
        l.area_or_district,
        'Unknown'
    ) AS district,

    t.transport_mode,

    CASE
        WHEN t.is_weekend = 1 THEN 'Weekend'
        ELSE 'Weekday'
    END AS day_type,

    SUM(t.trip_count) AS total_trips,

    COUNT(DISTINCT t.date) AS number_of_days,

    ROUND(
        SUM(t.trip_count)::NUMERIC /
        NULLIF(COUNT(DISTINCT t.date), 0),
        2
    ) AS average_daily_trips

FROM fact_mobility_trips AS t

JOIN dim_locations AS l
    ON t.location_id = l.location_id

WHERE t.is_weekend IS NOT NULL

GROUP BY
    l.area_or_district,
    t.transport_mode,
    t.is_weekend

ORDER BY
    district,
    t.transport_mode,
    day_type;
"""


# ============================================================
# Execute SQL query and return DataFrame
# ============================================================

def execute_query(engine, query):
    """
    Execute a SQL query using the existing SQLAlchemy engine.
    Return the query result as a Pandas DataFrame.
    """

    # Works with SQLAlchemy 1.4 (used by Airflow) and 2.x
    with engine.connect() as connection:
        rows = connection.execute(text(query))
        return pd.DataFrame(rows.fetchall(), columns=list(rows.keys()))


# ============================================================
# Run all analytics queries
# ============================================================

def run_analytics(engine):

    results = {
        "query_1": execute_query(engine, QUERY_1),
        "query_2": execute_query(engine, QUERY_2),
        "query_3": execute_query(engine, QUERY_3),
    }

    return results
# ============================================================
# Run Analytics
# ============================================================

if __name__ == "__main__":

    engine = get_db_engine()

    results = run_analytics(engine)

    for query_name, df in results.items():

        print(f"\n{'=' * 60}")
        print(query_name.upper())
        print('=' * 60)

        if df.empty:
            print("No data found.")
        else:
            print(df.to_string(index=False))

    engine.dispose()

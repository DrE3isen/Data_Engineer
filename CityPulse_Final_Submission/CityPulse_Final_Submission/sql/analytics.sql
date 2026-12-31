
-- ============================================================
-- CityPulse - Part 2
-- Task 2.1: SQL Analytics
-- ============================================================


-- ============================================================
-- QUERY 1:
-- Identify locations and hours with highest mobility demand
-- ============================================================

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


-- ============================================================
-- QUERY 2:
-- Compare mobility demand on rainy and non-rainy days
-- ============================================================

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


-- ============================================================
-- QUERY 3:
-- Compare weekday and weekend demand by district
-- ============================================================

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

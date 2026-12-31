
SELECT 'dim_locations' AS table_name, COUNT(*) AS row_count FROM dim_locations
UNION ALL
SELECT 'fact_weather_daily', COUNT(*) FROM fact_weather_daily
UNION ALL
SELECT 'dim_stations', COUNT(*) FROM dim_stations
UNION ALL
SELECT 'fact_mobility_trips', COUNT(*) FROM fact_mobility_trips;


SELECT location_id, date, COUNT(*)
FROM fact_weather_daily
GROUP BY location_id, date
HAVING COUNT(*) > 1;

SELECT trip_id, COUNT(*)
FROM fact_mobility_trips
GROUP BY trip_id
HAVING COUNT(*) > 1;


SELECT
    COUNT(*) AS total_trips,
    COUNT(w.weather_id) AS matched_weather_trips,
    ROUND(COUNT(w.weather_id)::NUMERIC / NULLIF(COUNT(*), 0) * 100, 2) AS match_rate_pct
FROM fact_mobility_trips t
LEFT JOIN fact_weather_daily w
    ON t.location_id = w.location_id AND t.date = w.date;


SELECT
    w.weather_category,
    COUNT(t.trip_id) AS total_trips,
    ROUND(AVG(t.trip_duration_minutes)::NUMERIC, 2) AS avg_duration_min
FROM fact_mobility_trips t
JOIN fact_weather_daily w
    ON t.location_id = w.location_id AND t.date = w.date
GROUP BY w.weather_category
ORDER BY total_trips DESC;
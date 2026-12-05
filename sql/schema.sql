
CREATE TABLE IF NOT EXISTS dim_locations (
    location_id VARCHAR(50) PRIMARY KEY,
    location_name VARCHAR(120) NOT NULL,
    area_or_district VARCHAR(120),
    transport_mode VARCHAR(60) NOT NULL DEFAULT 'Bicycle Share'
);


INSERT INTO dim_locations
    (location_id, location_name, area_or_district, transport_mode)
VALUES
    ('NYC', 'New York City', 'New York City', 'Bicycle Share'),
    ('JERSEY_CITY', 'Jersey City', NULL, 'Weather Only'),
    ('HOBOKEN', 'Hoboken', NULL, 'Weather Only')
ON CONFLICT (location_id) DO NOTHING;


CREATE TABLE IF NOT EXISTS fact_weather_daily (
    weather_id SERIAL PRIMARY KEY,
    location_id VARCHAR(50) NOT NULL REFERENCES dim_locations(location_id),
    location_name VARCHAR(120),
    country VARCHAR(80),
    date DATE NOT NULL,
    temperature_celsius DOUBLE PRECISION,
    rainfall_mm DOUBLE PRECISION,
    relative_humidity_percent DOUBLE PRECISION,
    wind_speed_kmh DOUBLE PRECISION,
    heavy_rain_flag INTEGER NOT NULL DEFAULT 0,
    high_wind_flag INTEGER NOT NULL DEFAULT 0,
    weather_category VARCHAR(50),
    CONSTRAINT uq_weather_location_date UNIQUE (location_id, date)
);


CREATE TABLE IF NOT EXISTS dim_stations (
    station_id VARCHAR(50) PRIMARY KEY,
    station_name VARCHAR(200),
    city_id VARCHAR(50),
    area_or_district VARCHAR(120),
    transport_mode VARCHAR(60) NOT NULL DEFAULT 'Bicycle Share',
    latitude DOUBLE PRECISION,
    longitude DOUBLE PRECISION
);


CREATE TABLE IF NOT EXISTS fact_mobility_trips (
    trip_id VARCHAR(100) PRIMARY KEY,
    trip_timestamp TIMESTAMP NOT NULL,
    end_timestamp TIMESTAMP,
    date DATE NOT NULL,
    location_id VARCHAR(50) NOT NULL REFERENCES dim_locations(location_id),
    location_name VARCHAR(120),
    start_station_id VARCHAR(50),
    start_station_name VARCHAR(200),
    end_station_id VARCHAR(50),
    end_station_name VARCHAR(200),
    trip_count INTEGER NOT NULL DEFAULT 1,
    transport_mode VARCHAR(60) NOT NULL DEFAULT 'Bicycle Share',
    rideable_type VARCHAR(60),
    member_type VARCHAR(60),
    start_lat DOUBLE PRECISION,
    start_lng DOUBLE PRECISION,
    trip_duration_minutes DOUBLE PRECISION,
    hour INTEGER,
    day_of_week VARCHAR(20),
    day_of_week_num INTEGER,
    is_weekend INTEGER,
    time_of_day VARCHAR(20)
);


CREATE INDEX IF NOT EXISTS idx_trips_location_date ON fact_mobility_trips (location_id, date);
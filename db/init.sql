CREATE TABLE IF NOT EXISTS fact_rides (
    trip_id VARCHAR(255) PRIMARY KEY,
    driver_id VARCHAR(255),
    passenger_id VARCHAR(255),
    pickup_zone VARCHAR(255),
    dropoff_zone VARCHAR(255),
    fare_amount NUMERIC(10,2),
    distance_km NUMERIC(10,2),
    passenger_count INTEGER,
    payment_type VARCHAR(50),
    timestamp TIMESTAMP
);
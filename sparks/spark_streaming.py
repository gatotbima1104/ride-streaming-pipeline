import psycopg2
from constants import (
    HOST,
    DATABASE_NAME,
    DATABASE_PASSWORD,
    DATABASE_USER,
    PORT
)

class PostgresLoader:
    def __init__(self):
        self.conn = psycopg2.connect(
            host=HOST,
            database=DATABASE_NAME,
            user=DATABASE_USER,
            password=DATABASE_PASSWORD,
            port=PORT
        )
        
        self.cursor = self.conn.cursor()
        
    def insert_ride(self, ride):
        self.cursor.execute(
            """
            INSERT INTO fact_rides (
                trip_id,
                driver_id,
                passenger_id,
                pickup_zone,
                dropoff_zone,
                fare_amount,
                distance_km,
                passenger_count,
                payment_type,
                timestamp
            )
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            ON CONFLICT (trip_id) DO NOTHING
            """,
            (
                ride["trip_id"],
                ride["driver_id"],
                ride["passenger_id"],
                ride["pickup_zone"],
                ride["dropoff_zone"],
                ride["fare_amount"],
                ride["distance_km"],
                ride["passenger_count"],
                ride["payment_type"],
                ride["timestamp"],
            )
        )
        
        self.conn.commit()
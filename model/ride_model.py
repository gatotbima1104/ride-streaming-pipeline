
from enum import Enum
from dataclasses import dataclass
from datetime import datetime

class PaymentMethod(Enum):
    CARD = 1
    CASH = 2

@dataclass
class TripModel:
    trip_id: str
    driver_id: str
    passenger_id: str
    pickup_zone: str
    dropoff_zone: str
    fare_amount: float
    distance_km: float
    passenger_count: int
    payment_type: PaymentMethod
    timestamp: datetime
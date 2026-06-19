from faker import Faker
from abc import ABC, abstractmethod
from model.ride_model import TripModel, PaymentMethod
import random
import json
from dataclasses import dataclass, asdict
from pathlib import Path

class Generator(ABC):
    def __init__(self):
        self.fake = Faker()

    @abstractmethod
    def generate_content():
        pass

class RideGenerator(Generator):
    
    def generate_content(self, total_number: int = 50) -> list[TripModel]:
        """Generate ride content"""
        trips = []

        for _ in range(total_number):
            trip = TripModel(
                trip_id=self.fake.uuid4(),
                driver_id=self.fake.uuid4(),
                passenger_id=self.fake.uuid4(),
                pickup_zone=self.fake.city(),
                dropoff_zone=self.fake.city(),
                fare_amount=round(random.uniform(1.5, 99.99), 2),
                distance_km=round(random.uniform(0.5, 50), 2),
                passenger_count=random.randint(1, 4),
                payment_type=random.choice(list(PaymentMethod)).name,
                timestamp=self.fake.date_time_between(start_date="-30d", end_date="now"),
            )

            trips.append(trip)

        return trips

    def save_to_json(self, output_file: str, data: list[dataclass]):
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_file, "w+") as f:
            json.dump([asdict(item) for item in data], f, indent=4, default=str)


# generator = RideGenerator()
# output_file = "data/raw/trips.json"

# trips = generator.generate_content(total_number=500)
# generator.save_to_json(output_file, trips)

# print(f"Data Generated: {len(trips)} -- {output_file}")
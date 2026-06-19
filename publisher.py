from db.generator import RideGenerator
from pubsub.ride_publisher import KafkaPublisher
from constants import TOPIC

from dataclasses import asdict
import time

generator = RideGenerator()
publisher = KafkaPublisher()

while True:
    trips = generator.generate_content(1)
    for trip in trips:
        publisher.publish(
            topic=TOPIC,
            message=asdict(trip)
        )
        
        print(f"[PRODUCER] Sent: {trip.driver_id}")
    
    time.sleep(1)


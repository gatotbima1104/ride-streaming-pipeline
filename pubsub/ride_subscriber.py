import json
from kafka import KafkaConsumer

from sparks.spark_streaming import PostgresLoader

class KafkaSubscriber():
    def __init__(self, topic):
        self.topic = topic
        self.subscriber = KafkaConsumer(
            topic,
            bootstrap_servers="localhost:9092",
            auto_offset_reset="earliest",
            value_deserializer=lambda x: json.loads(x.decode("utf-8"))   
        )
        self.loader = PostgresLoader()
    
    def subscribe(self):
        for message in self.subscriber:
            ride = message.value
            self.loader.insert_ride(ride)
            
            print(f"[CONSUMER] Received: {message.value['driver_id']}")
        
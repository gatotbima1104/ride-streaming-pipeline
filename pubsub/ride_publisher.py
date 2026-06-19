from kafka import KafkaProducer
import json

class KafkaPublisher():
    def __init__(self):
        self.publisher =  KafkaProducer(
            bootstrap_servers='localhost:9092',
            value_serializer=lambda v: json.dumps(v, default=str).encode('utf-8')  # Serialize data to JSON
        )
    
    def publish(self, topic: str, message: str):
        self.publisher.send(topic, message)
        self.publisher.flush() 
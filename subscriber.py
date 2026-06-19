from pubsub.ride_subscriber import KafkaSubscriber
from constants import TOPIC

subscriber = KafkaSubscriber(TOPIC)
subscriber.subscribe()
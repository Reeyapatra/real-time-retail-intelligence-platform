from kafka import KafkaProducer
import json

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

order_event = {
    "order_id": "5001",
    "product": "Wireless Mouse",
    "quantity": 2,
    "price": 25.99
}

producer.send("orders", order_event)
producer.flush()

print("Order sent successfully!")


from kafka import KafkaProducer
import json
import random
import time
from datetime import datetime

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

products = [
    "Laptop",
    "Mouse",
    "Keyboard",
    "Monitor",
    "Headphones"
]

order_id = 1000

while True:
    order = {
        "order_id": order_id,
        "customer_id": random.randint(100, 999),
        "product": random.choice(products),
        "quantity": random.randint(1, 5),
        "price": round(random.uniform(10, 1000), 2),
        "timestamp": datetime.now().isoformat()
    }

    producer.send("orders", order)
    producer.flush()

    print(f"Sent: {order}")

    order_id += 1

    time.sleep(2)

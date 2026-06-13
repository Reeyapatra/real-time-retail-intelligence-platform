# Design Decision Log

---

## DD-001

### Problem

Need a technology to transport real-time retail events.

### Options Considered

- Apache Kafka
- RabbitMQ
- AWS Kinesis

### Chosen Solution

Apache Kafka

### Reasoning

Kafka is the industry standard for high-volume event streaming and is widely used by large technology companies. It supports scalable real-time processing and integrates well with Spark Structured Streaming.

### Tradeoffs

Pros:
- High throughput
- Fault tolerant
- Strong industry adoption
- Excellent resume value

Cons:
- More complex than RabbitMQ
- Requires additional infrastructure

---

## DD-002

### Problem

Need a streaming processing engine.

### Options Considered

- Apache Spark Structured Streaming
- Apache Flink

### Chosen Solution

Apache Spark Structured Streaming

### Reasoning

Spark is widely adopted in enterprise data engineering teams and integrates naturally with Kafka, Data Lakes, and Snowflake.

### Tradeoffs

Pros:
- Strong ecosystem
- Enterprise adoption
- Easier learning curve

Cons:
- Slightly higher latency than Flink

---

## DD-003

### Problem

Need an analytics warehouse.

### Options Considered

- Snowflake
- Redshift
- BigQuery

### Chosen Solution

Snowflake

### Reasoning

Snowflake is highly recognized in the data engineering market and provides excellent separation of storage and compute.

### Tradeoffs

Pros:
- Strong market demand
- Easy scalability
- Modern architecture

Cons:
- Usage costs in production

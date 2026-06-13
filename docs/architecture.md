# Real-Time Retail Intelligence Platform Architecture

## Business Flow

Customer Places Order
        ↓
Retail Event Generated
        ↓
Kafka Topic
        ↓
Spark Structured Streaming
        ↓
Bronze Layer (Raw Data)
        ↓
Silver Layer (Clean Data)
        ↓
Gold Layer (Business Metrics)
        ↓
Snowflake Warehouse
        ↓
dbt Models
        ↓
Dashboard (Tableau / Power BI)

## Components

1. Kafka
Purpose:
Transport real-time events.

2. Spark Structured Streaming
Purpose:
Process streaming events.

3. Bronze Layer
Purpose:
Store raw events exactly as received.

4. Silver Layer
Purpose:
Store cleaned and validated data.

5. Gold Layer
Purpose:
Store business-ready metrics.

6. Snowflake
Purpose:
Analytics warehouse.

7. dbt
Purpose:
Business transformations.

8. Dashboard
Purpose:
Business reporting and KPIs.


# Data Dictionary

## Retail Order Event Schema v1

| Field | Data Type | Description |
|---------|---------|---------|
| event_id | STRING | Unique event identifier |
| event_type | STRING | ORDER_CREATED, PAYMENT_COMPLETED, ORDER_CANCELLED, ORDER_SHIPPED, ORDER_DELIVERED |
| order_id | STRING | Unique order identifier |
| customer_id | STRING | Customer identifier |
| product_id | STRING | Product identifier |
| quantity | INTEGER | Number of products ordered |
| unit_price | DECIMAL | Price per unit |
| total_amount | DECIMAL | quantity × unit_price |
| payment_method | STRING | Credit Card, Debit Card, PayPal, Apple Pay |
| city | STRING | Customer city |
| state | STRING | Customer state |
| order_timestamp | TIMESTAMP | Time event occurred |
| product_name | STRING | Product name |
| category | STRING | Product category |
| customer_segment | STRING | Customer segment |

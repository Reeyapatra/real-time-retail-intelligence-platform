# Real-Time Retail Intelligence Platform

## Project Overview

The Real-Time Retail Intelligence Platform is an end-to-end Data Engineering and DataOps project that simulates real-time retail order processing and analytics.

The platform captures retail order events, streams them through Kafka, processes them using Spark Structured Streaming, stores them in a layered data lake, loads curated data into Snowflake, transforms warehouse models using dbt, validates data quality using Great Expectations, orchestrates workflows using Airflow, and serves business insights through a BI dashboard.

## Business Problem

Modern retail companies need to understand customer orders, revenue, product demand, cancellations, and fulfillment performance as quickly as possible.

Traditional batch reporting can delay visibility into operational issues such as payment failures, order cancellations, regional sales drops, or delivery delays.

This project simulates a real-time retail intelligence system that helps business and operations teams monitor key retail metrics continuously.

## Business Questions

This platform is designed to answer:

- How many orders are being created in real time?
- What is the current revenue trend?
- Which products are selling the most?
- Which regions are generating the highest sales?
- What percentage of orders are cancelled?
- Are there duplicate, invalid, or incomplete order events?
- How reliable is the data pipeline from ingestion to dashboard?

## Initial Event Types

The first version of the platform will support these retail events:

- ORDER_CREATED
- PAYMENT_COMPLETED
- ORDER_CANCELLED
- ORDER_SHIPPED
- ORDER_DELIVERED

## Current Status

Day 1: Repository and documentation foundation completed.  
Day 2: Business problem and event schema design in progress.

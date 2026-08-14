# SwiftRoute Logistics Architecture

SwiftRoute Logistics is a local, production-style data engineering platform for monitoring package delivery operations.

```text
Synthetic Generator -> Kafka delivery_events -> Python Consumer -> PostgreSQL raw
                                                        |
Historical Batch Loader -> PostgreSQL raw --------------+
                                                        |
                                                        v
                                  dbt staging/intermediate/marts
                                                        |
                                  FastAPI analytics API + Streamlit dashboard
                                                        |
                                             Airflow scheduled orchestration
```

## Data Flow

Historical runs generate customers, drivers, vehicles, warehouses, routes, deliveries, and delivery events. The batch command loads those records into `raw` PostgreSQL tables. dbt then transforms raw operational data into staging views, intermediate delivery status/metric models, and analytics fact/dimension tables.

Streaming runs publish JSON delivery events to Kafka. The consumer validates each event, writes it idempotently to `raw.delivery_events`, compares ETA against expected delivery time where the delivery exists, and emits `DELAY_DETECTED` alerts when appropriate.

## Schemas

`raw` preserves operational source records and original Kafka JSON payloads.

`staging` standardizes source fields through dbt views.

`analytics` contains warehouse-style dimensions, facts, KPI marts, and daily KPI snapshots.

## Delay Detection

The first version is deterministic:

```text
delay_minutes = max(estimated_arrival_time - expected_delivery_time, 0)
is_likely_delayed = delay_minutes > 0
```

When the condition is true for an active delivery event, the consumer writes and publishes a `DELAY_DETECTED` event. The design leaves room to replace deterministic ETA with an ML model later.

## Reliability

The raw event table uses `event_id` as a primary key, so the Kafka consumer can restart and replay without duplicating events. Invalid messages are logged and skipped after validation. Database queries are wrapped with rollback handling and the API returns a 503 for database outages.


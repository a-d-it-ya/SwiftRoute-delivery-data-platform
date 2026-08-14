# SwiftRoute Logistics Data Platform

SwiftRoute Logistics Data Platform is a portfolio-grade real-time delivery and logistics monitoring system. It demonstrates practical data engineering work: synthetic operational data generation, Kafka streaming, PostgreSQL raw storage, dbt dimensional modeling, Airflow orchestration, data quality checks, FastAPI analytics endpoints, and a Streamlit operations dashboard.

## Problem Statement

SwiftRoute Logistics delivers packages between major cities. Operations teams need to know which deliveries are active, delayed, cancelled, or completed; which routes and drivers perform poorly; and when a delivery is likely to miss its expected delivery time.

## Architecture

```text
                    Synthetic Data Generator
                              |
                    Delivery Events / GPS
                              v
                       Kafka delivery_events
                              |
                              v
                     Python Kafka Consumer
                              |
                              v
                  PostgreSQL raw / operational
                              |
                              v
                         dbt transforms
                              |
                              v
              analytics facts, dimensions, KPI marts
                    |                         |
                    v                         v
              FastAPI REST API             Airflow DAGs
                    |
                    v
             Streamlit Dashboard
```

## Technologies

Python powers generation, validation, ingestion, API logic, and jobs. PostgreSQL stores raw events and analytics models. Kafka carries live delivery events. dbt models the warehouse. Airflow schedules batch and quality pipelines. FastAPI exposes operational metrics. Streamlit provides the dashboard. Docker Compose runs the local stack.

## Data Flow

```text
Generator -> Kafka -> Consumer -> PostgreSQL -> dbt -> Analytics -> API -> Dashboard
```

Batch mode creates historical customers, drivers, vehicles, warehouses, routes, deliveries, and event histories. Streaming mode continuously emits delivery lifecycle events to Kafka. The consumer validates events, persists raw JSON payloads, and detects delay alerts. dbt builds facts, dimensions, and KPI marts consumed by the API and dashboard.

## Database Schema

Raw tables include `raw.customers`, `raw.drivers`, `raw.vehicles`, `raw.warehouses`, `raw.routes`, `raw.deliveries`, and `raw.delivery_events`.

Analytics tables include `analytics.dim_customer`, `analytics.dim_driver`, `analytics.dim_vehicle`, `analytics.dim_route`, `analytics.dim_date`, `analytics.dim_location`, `analytics.fact_delivery`, `analytics.fact_delivery_event`, `analytics.delivery_performance`, `analytics.driver_performance`, `analytics.route_performance`, and `analytics.daily_delivery_metrics`.

## Delay Detection

For every active event tied to a known delivery:

```text
if estimated_arrival_time > expected_delivery_time:
    delay_minutes = estimated_arrival_time - expected_delivery_time
    event_type = DELAY_DETECTED
    status = LIKELY_DELAYED
```

This deterministic foundation is intentionally simple and can later be replaced by ML-based ETA prediction.

## How to Run

```bash
cp .env.example .env
docker compose up -d
```

Services:

```text
API:        http://localhost:8000/docs
Dashboard:  http://localhost:8501
Airflow:    http://localhost:8080
PostgreSQL: localhost:5432
Kafka:      localhost:29092
```

Generate historical data and build analytics:

```bash
docker compose exec api python -m src.data_generator.batch --days 30 --load
docker compose exec api sh -c "cd dbt && dbt build --profiles-dir ."
```

Run streaming producer:

```bash
docker compose run --rm data-generator python -m src.data_generator.streaming
```

The `consumer` service starts with Compose and writes Kafka events to PostgreSQL.

## Example API Requests

```bash
curl http://localhost:8000/health
curl http://localhost:8000/metrics/overview
curl http://localhost:8000/metrics/daily
curl http://localhost:8000/routes
curl http://localhost:8000/drivers/drv_0001/performance
curl http://localhost:8000/deliveries/del_0000001/events
```

## Airflow DAGs

`historical_etl` generates and loads historical data, runs dbt staging/marts, and executes quality checks.

`daily_kpi_pipeline` refreshes analytics models and upserts daily KPI snapshots.

`data_quality_checks` runs dbt tests plus custom null, duplicate, timestamp, status, referential, coordinate, and duration checks.

## Data Quality and Tests

dbt validates unique IDs, not-null fields, accepted statuses, accepted event types, and relationships. Python quality checks detect duplicate events, invalid timestamps, orphan event references, impossible coordinates, and negative delivery durations.

Run tests:

```bash
pytest
```

## Dashboard Screenshots

Screenshots can be added here after running the local dashboard:

```text
docs/screenshots/overview.png
docs/screenshots/route-performance.png
docs/screenshots/live-monitoring.png
```

## Engineering Decisions

The project separates raw ingestion from analytics models using schemas. Kafka messages are JSON because they are easy to inspect and evolve. The consumer is idempotent through `event_id` conflict handling. dbt owns analytical transformations instead of burying business logic inside the API. The dashboard queries the API instead of reading from hardcoded demo values.

## Future Improvements

ML-based ETA prediction, Spark for high-volume processing, cloud deployment on AWS/GCP/Azure, a data lake, Kubernetes, real GPS provider integration, Prometheus/Grafana monitoring, CI/CD, and stronger contract testing.


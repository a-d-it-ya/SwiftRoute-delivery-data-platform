import logging
from collections.abc import Iterable
from typing import Any
from sqlalchemy import text
from src.database.connection import get_session

logger = logging.getLogger(__name__)


def bulk_insert(table: str, records: Iterable[dict[str, Any]], conflict_key: str) -> int:
    rows = list(records)
    if not rows:
        return 0
    columns = list(rows[0].keys())
    placeholders = ", ".join("cast(:payload as jsonb)" if col == "payload" else f":{col}" for col in columns)
    sql = text(
        f"""
        insert into {table} ({", ".join(columns)})
        values ({placeholders})
        on conflict ({conflict_key}) do nothing
        """
    )
    with get_session() as session:
        result = session.execute(sql, rows)
        logger.info("bulk_insert table=%s attempted=%s inserted=%s", table, len(rows), result.rowcount)
        return result.rowcount or 0


def load_historical_dataset(dataset: Any) -> dict[str, int]:
    counts = {
        "customers": bulk_insert("raw.customers", dataset.customers, "customer_id"),
        "vehicles": bulk_insert("raw.vehicles", dataset.vehicles, "vehicle_id"),
        "drivers": bulk_insert("raw.drivers", dataset.drivers, "driver_id"),
        "warehouses": bulk_insert("raw.warehouses", dataset.warehouses, "warehouse_id"),
        "routes": bulk_insert("raw.routes", dataset.routes, "route_id"),
        "deliveries": bulk_insert("raw.deliveries", dataset.deliveries, "delivery_id"),
        "events": bulk_insert("raw.delivery_events", [_event_record(event) for event in dataset.events], "event_id"),
    }
    logger.info("historical_dataset_loaded counts=%s", counts)
    return counts


def _event_record(event: dict[str, Any]) -> dict[str, Any]:
    import json

    return {
        "event_id": event["event_id"],
        "delivery_id": event["delivery_id"],
        "driver_id": event.get("driver_id"),
        "event_type": event["event_type"],
        "event_timestamp": event["event_timestamp"],
        "latitude": event.get("latitude"),
        "longitude": event.get("longitude"),
        "status": event.get("status"),
        "estimated_arrival_time": event.get("estimated_arrival_time"),
        "payload": json.dumps(event),
    }

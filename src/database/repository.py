import logging
from datetime import datetime
from typing import Any
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from src.database.connection import get_session

logger = logging.getLogger(__name__)


def insert_raw_event(event: dict[str, Any]) -> bool:
    """Insert one Kafka event into raw.delivery_events. Returns False for duplicates."""
    sql = text(
        """
        insert into raw.delivery_events (
            event_id, delivery_id, driver_id, event_type, event_timestamp,
            latitude, longitude, status, estimated_arrival_time, payload, ingested_at
        )
        values (
            :event_id, :delivery_id, :driver_id, :event_type, :event_timestamp,
            :latitude, :longitude, :status, :estimated_arrival_time,
            cast(:payload as jsonb), now()
        )
        on conflict (event_id) do nothing
        """
    )
    params = {
        "event_id": event["event_id"],
        "delivery_id": event["delivery_id"],
        "driver_id": event.get("driver_id"),
        "event_type": event["event_type"],
        "event_timestamp": event["event_timestamp"],
        "latitude": event.get("latitude"),
        "longitude": event.get("longitude"),
        "status": event.get("status"),
        "estimated_arrival_time": event.get("estimated_arrival_time"),
        "payload": __import__("json").dumps(event),
    }
    try:
        with get_session() as session:
            result = session.execute(sql, params)
            inserted = result.rowcount == 1
            if not inserted:
                logger.info("duplicate_event_skipped event_id=%s", event["event_id"])
            return inserted
    except IntegrityError:
        logger.exception("raw_event_integrity_error event_id=%s", event.get("event_id"))
        return False


def fetch_one(query: str, params: dict[str, Any] | None = None) -> dict[str, Any] | None:
    with get_session() as session:
        row = session.execute(text(query), params or {}).mappings().first()
        return dict(row) if row else None


def fetch_all(query: str, params: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    with get_session() as session:
        rows = session.execute(text(query), params or {}).mappings().all()
        return [dict(row) for row in rows]


def database_now() -> datetime:
    row = fetch_one("select now() as now")
    return row["now"]


from datetime import datetime, timezone
from typing import Any
from uuid import uuid4


def parse_ts(value: str | datetime | None) -> datetime | None:
    if value is None or isinstance(value, datetime):
        return value
    normalized = value.replace("Z", "+00:00")
    return datetime.fromisoformat(normalized)


def calculate_delay_minutes(expected_delivery_time: str | datetime, estimated_arrival_time: str | datetime) -> int:
    expected = parse_ts(expected_delivery_time)
    estimated = parse_ts(estimated_arrival_time)
    if expected is None or estimated is None:
        return 0
    delay = int((estimated - expected).total_seconds() // 60)
    return max(delay, 0)


def is_likely_delayed(expected_delivery_time: str | datetime, estimated_arrival_time: str | datetime) -> bool:
    return calculate_delay_minutes(expected_delivery_time, estimated_arrival_time) > 0


def build_delay_event(source_event: dict[str, Any], expected_delivery_time: str | datetime) -> dict[str, Any] | None:
    eta = source_event.get("estimated_arrival_time")
    if not eta or not is_likely_delayed(expected_delivery_time, eta):
        return None
    delay_minutes = calculate_delay_minutes(expected_delivery_time, eta)
    return {
        "event_id": f"evt_delay_{uuid4().hex}",
        "delivery_id": source_event["delivery_id"],
        "driver_id": source_event.get("driver_id"),
        "event_type": "DELAY_DETECTED",
        "event_timestamp": datetime.now(timezone.utc).isoformat(),
        "latitude": source_event.get("latitude"),
        "longitude": source_event.get("longitude"),
        "status": "LIKELY_DELAYED",
        "estimated_arrival_time": eta,
        "metadata": {
            "source_event_id": source_event.get("event_id"),
            "expected_delivery_time": parse_ts(expected_delivery_time).isoformat()
            if parse_ts(expected_delivery_time)
            else expected_delivery_time,
            "delay_minutes": delay_minutes,
        },
    }


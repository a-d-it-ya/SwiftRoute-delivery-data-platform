from src.processing.delay_detection import build_delay_event, calculate_delay_minutes, is_likely_delayed


def test_calculates_positive_delay_minutes():
    delay = calculate_delay_minutes("2026-08-14T10:00:00Z", "2026-08-14T10:37:00Z")
    assert delay == 37


def test_negative_delay_is_clamped_to_zero():
    delay = calculate_delay_minutes("2026-08-14T10:00:00Z", "2026-08-14T09:50:00Z")
    assert delay == 0


def test_builds_delay_event_from_late_eta():
    event = {
        "event_id": "evt_1",
        "delivery_id": "del_1",
        "driver_id": "drv_1",
        "event_type": "LOCATION_UPDATE",
        "event_timestamp": "2026-08-14T09:30:00Z",
        "latitude": 17.0,
        "longitude": 78.0,
        "status": "IN_TRANSIT",
        "estimated_arrival_time": "2026-08-14T10:15:00Z",
    }
    alert = build_delay_event(event, "2026-08-14T10:00:00Z")
    assert is_likely_delayed("2026-08-14T10:00:00Z", event["estimated_arrival_time"])
    assert alert is not None
    assert alert["event_type"] == "DELAY_DETECTED"
    assert alert["metadata"]["delay_minutes"] == 15


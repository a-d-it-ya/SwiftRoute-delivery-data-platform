from src.processing.validation import validate_delivery_event


def valid_event():
    return {
        "event_id": "evt_1",
        "delivery_id": "del_1",
        "driver_id": "drv_1",
        "event_type": "LOCATION_UPDATE",
        "event_timestamp": "2026-08-14T10:15:00Z",
        "latitude": 17.385,
        "longitude": 78.4867,
        "status": "IN_TRANSIT",
        "estimated_arrival_time": "2026-08-14T11:10:00Z",
        "metadata": {},
    }


def test_valid_delivery_event_passes_validation():
    ok, errors = validate_delivery_event(valid_event())
    assert ok
    assert errors == []


def test_invalid_event_type_fails_validation():
    event = valid_event()
    event["event_type"] = "TELEPORTED"
    ok, errors = validate_delivery_event(event)
    assert not ok
    assert any("invalid event_type" in error for error in errors)


def test_invalid_coordinates_fail_validation():
    event = valid_event()
    event["latitude"] = 120
    ok, errors = validate_delivery_event(event)
    assert not ok
    assert errors


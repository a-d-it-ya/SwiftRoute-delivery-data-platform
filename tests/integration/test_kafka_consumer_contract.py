from src.processing.validation import validate_delivery_event


def test_kafka_message_contract_matches_raw_event_shape():
    message = {
        "event_id": "evt_contract",
        "delivery_id": "del_contract",
        "driver_id": "drv_contract",
        "event_type": "LOCATION_UPDATE",
        "event_timestamp": "2026-08-14T10:15:00Z",
        "latitude": 17.385,
        "longitude": 78.4867,
        "status": "IN_TRANSIT",
        "estimated_arrival_time": "2026-08-14T11:10:00Z",
        "metadata": {"route_id": "rte_0001"},
    }
    ok, errors = validate_delivery_event(message)
    assert ok, errors


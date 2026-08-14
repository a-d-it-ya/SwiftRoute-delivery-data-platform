from src.data_generator.generators import generate_dataset


def test_generator_creates_correlated_dataset():
    dataset = generate_dataset(days=1, deliveries_per_day=10)
    assert len(dataset.customers) > 0
    assert len(dataset.drivers) > 0
    assert len(dataset.deliveries) == 10
    assert len(dataset.events) >= 10
    delivery_ids = {delivery["delivery_id"] for delivery in dataset.deliveries}
    assert all(event["delivery_id"] in delivery_ids for event in dataset.events)


def test_generator_creates_delay_events_when_eta_exceeds_expected():
    dataset = generate_dataset(days=2, deliveries_per_day=50)
    delay_events = [event for event in dataset.events if event["event_type"] == "DELAY_DETECTED"]
    assert delay_events
    assert all(event["metadata"]["delay_minutes"] > 0 for event in delay_events)


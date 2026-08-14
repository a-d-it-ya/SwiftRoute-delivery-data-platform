import json
import logging
from kafka import KafkaConsumer, KafkaProducer
from kafka.errors import KafkaError
from src.config.settings import get_settings
from src.database.repository import fetch_one, insert_raw_event
from src.processing.delay_detection import build_delay_event
from src.processing.validation import validate_delivery_event
from src.logging_config import configure_logging

logger = logging.getLogger(__name__)


def get_expected_delivery_time(delivery_id: str) -> str | None:
    row = fetch_one("select expected_delivery_time from raw.deliveries where delivery_id = :delivery_id", {"delivery_id": delivery_id})
    return row["expected_delivery_time"].isoformat() if row and row.get("expected_delivery_time") else None


def run_consumer() -> None:
    configure_logging()
    settings = get_settings()
    consumer = KafkaConsumer(
        settings.kafka_topic,
        bootstrap_servers=settings.kafka_bootstrap_servers.split(","),
        group_id=settings.kafka_consumer_group,
        enable_auto_commit=False,
        auto_offset_reset="earliest",
        value_deserializer=lambda value: json.loads(value.decode("utf-8")),
        consumer_timeout_ms=1000,
    )
    alert_producer = KafkaProducer(
        bootstrap_servers=settings.kafka_bootstrap_servers.split(","),
        value_serializer=lambda value: json.dumps(value).encode("utf-8"),
        key_serializer=lambda value: value.encode("utf-8") if value else None,
        retries=5,
    )
    logger.info("consumer_started topic=%s group=%s", settings.kafka_topic, settings.kafka_consumer_group)
    processed = failed = delays = 0
    try:
        while True:
            for message in consumer:
                event = message.value
                valid, errors = validate_delivery_event(event)
                if not valid:
                    failed += 1
                    logger.warning("invalid_event event_id=%s errors=%s", event.get("event_id"), errors)
                    consumer.commit()
                    continue
                if insert_raw_event(event):
                    processed += 1
                expected = get_expected_delivery_time(event["delivery_id"])
                if expected and event["event_type"] in {"LOCATION_UPDATE", "OUT_FOR_DELIVERY"}:
                    delay_event = build_delay_event(event, expected)
                    if delay_event:
                        insert_raw_event(delay_event)
                        alert_producer.send(settings.kafka_alert_topic, key=delay_event["delivery_id"], value=delay_event).get(timeout=10)
                        delays += 1
                        logger.info("delay_detected delivery_id=%s delay_minutes=%s", delay_event["delivery_id"], delay_event["metadata"]["delay_minutes"])
                consumer.commit()
            logger.info("consumer_heartbeat processed=%s failed=%s delays=%s", processed, failed, delays)
    except KafkaError:
        logger.exception("consumer_kafka_error")
        raise
    finally:
        consumer.close()
        alert_producer.flush()
        alert_producer.close()


if __name__ == "__main__":
    run_consumer()


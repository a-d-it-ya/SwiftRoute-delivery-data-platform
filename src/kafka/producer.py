import json
import logging
from typing import Any
from kafka import KafkaProducer
from kafka.errors import KafkaError
from src.config.settings import get_settings

logger = logging.getLogger(__name__)


class DeliveryEventProducer:
    def __init__(self) -> None:
        settings = get_settings()
        self.topic = settings.kafka_topic
        self.producer = KafkaProducer(
            bootstrap_servers=settings.kafka_bootstrap_servers.split(","),
            value_serializer=lambda value: json.dumps(value).encode("utf-8"),
            key_serializer=lambda value: value.encode("utf-8") if value else None,
            retries=5,
            linger_ms=50,
        )

    def publish(self, event: dict[str, Any], topic: str | None = None) -> None:
        target_topic = topic or self.topic
        try:
            future = self.producer.send(target_topic, key=event.get("delivery_id"), value=event)
            future.get(timeout=10)
            logger.info("event_published topic=%s event_id=%s", target_topic, event.get("event_id"))
        except KafkaError:
            logger.exception("event_publish_failed topic=%s event_id=%s", target_topic, event.get("event_id"))
            raise

    def close(self) -> None:
        self.producer.flush()
        self.producer.close()


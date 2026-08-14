import logging
import random
import time
from datetime import datetime, timedelta, timezone
from src.config.settings import get_settings
from src.data_generator.generators import generate_drivers, generate_event_lifecycle, generate_routes, generate_vehicles
from src.kafka.producer import DeliveryEventProducer
from src.logging_config import configure_logging

logger = logging.getLogger(__name__)


def main() -> None:
    configure_logging()
    settings = get_settings()
    vehicles = generate_vehicles(40)
    drivers = generate_drivers(vehicles, 35)
    routes = generate_routes()
    producer = DeliveryEventProducer()
    sleep_seconds = 1 / max(settings.events_per_second, 0.1)
    logger.info("streaming_generator_started events_per_second=%s", settings.events_per_second)
    try:
        while True:
            route = random.choice(routes)
            driver = random.choice(drivers)
            pickup = datetime.now(timezone.utc) - timedelta(minutes=random.randint(5, 45))
            expected = pickup + timedelta(minutes=route["estimated_duration_minutes"])
            actual = expected + timedelta(minutes=random.choice([-5, 0, 10, 25, 55]))
            delivery_id = f"del_live_{int(time.time() * 1000)}_{random.randint(100, 999)}"
            events = generate_event_lifecycle(delivery_id, driver["driver_id"], route, pickup, expected, actual, cancelled=False)
            for event in events:
                producer.publish(event)
                time.sleep(sleep_seconds)
    finally:
        producer.close()


if __name__ == "__main__":
    main()


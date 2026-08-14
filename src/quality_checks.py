import logging
from sqlalchemy import text
from src.database.connection import get_session
from src.logging_config import configure_logging

logger = logging.getLogger(__name__)

CHECKS = {
    "null_required_event_fields": "select count(*) from raw.delivery_events where event_id is null or delivery_id is null or event_type is null or event_timestamp is null",
    "duplicate_events": "select count(*) from (select event_id from raw.delivery_events group by event_id having count(*) > 1) d",
    "invalid_event_timestamps": "select count(*) from raw.delivery_events where event_timestamp > now() + interval '1 day'",
    "invalid_delivery_statuses": "select count(*) from raw.deliveries where delivery_status not in ('CREATED','PICKED_UP','IN_TRANSIT','OUT_FOR_DELIVERY','DELIVERED','CANCELLED')",
    "orphan_delivery_events": "select count(*) from raw.delivery_events e left join raw.deliveries d using (delivery_id) where d.delivery_id is null and e.delivery_id not like 'del_live_%'",
    "impossible_coordinates": "select count(*) from raw.delivery_events where latitude not between -90 and 90 or longitude not between -180 and 180",
    "negative_delivery_duration": "select count(*) from raw.deliveries where actual_delivery_time is not null and actual_delivery_time < pickup_time",
}


def main() -> None:
    configure_logging()
    failures = {}
    with get_session() as session:
        for name, query in CHECKS.items():
            count = session.execute(text(query)).scalar_one()
            logger.info("quality_check name=%s failures=%s", name, count)
            if count:
                failures[name] = count
    if failures:
        raise SystemExit(f"Data quality checks failed: {failures}")


if __name__ == "__main__":
    main()


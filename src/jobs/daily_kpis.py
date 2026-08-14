import logging
from sqlalchemy import text
from src.database.connection import get_session
from src.logging_config import configure_logging

logger = logging.getLogger(__name__)


def main() -> None:
    configure_logging()
    sql = text(
        """
        insert into analytics.daily_kpis (
            metric_date, total_deliveries, completed_deliveries, cancelled_deliveries,
            delayed_deliveries, on_time_percentage, average_delivery_minutes, average_delay_minutes, calculated_at
        )
        select metric_date, total_deliveries, completed_deliveries, cancelled_deliveries,
               delayed_deliveries, on_time_percentage, average_delivery_minutes, average_delay_minutes, now()
        from analytics.daily_delivery_metrics
        on conflict (metric_date) do update set
            total_deliveries = excluded.total_deliveries,
            completed_deliveries = excluded.completed_deliveries,
            cancelled_deliveries = excluded.cancelled_deliveries,
            delayed_deliveries = excluded.delayed_deliveries,
            on_time_percentage = excluded.on_time_percentage,
            average_delivery_minutes = excluded.average_delivery_minutes,
            average_delay_minutes = excluded.average_delay_minutes,
            calculated_at = now()
        """
    )
    with get_session() as session:
        result = session.execute(sql)
        logger.info("daily_kpis_upserted rows=%s", result.rowcount)


if __name__ == "__main__":
    main()


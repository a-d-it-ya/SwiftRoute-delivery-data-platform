from fastapi import APIRouter, Query
from src.api.schemas.responses import DailyMetric, OverviewMetrics
from src.database.repository import fetch_all, fetch_one

router = APIRouter(tags=["metrics"])


@router.get("/metrics/overview", response_model=OverviewMetrics)
def overview() -> dict:
    row = fetch_one(
        """
        select
            count(*) filter (where delivery_status in ('CREATED','PICKED_UP','IN_TRANSIT','OUT_FOR_DELIVERY','LIKELY_DELAYED'))::int as active_deliveries,
            count(*) filter (where delivery_status = 'DELIVERED')::int as completed_deliveries,
            count(*) filter (where is_delayed)::int as delayed_deliveries,
            round(100.0 * avg(case when is_on_time then 1 else 0 end), 2)::float as on_time_percentage,
            round(avg(delivery_duration_minutes), 2)::float as average_delivery_minutes,
            round(avg(delay_minutes), 2)::float as average_delay_minutes
        from analytics.fact_delivery
        """
    )
    return row or {
        "active_deliveries": 0,
        "completed_deliveries": 0,
        "delayed_deliveries": 0,
        "on_time_percentage": None,
        "average_delivery_minutes": None,
        "average_delay_minutes": None,
    }


@router.get("/metrics/daily", response_model=list[DailyMetric])
def daily(limit: int = Query(30, ge=1, le=365)) -> list[dict]:
    return fetch_all("select * from analytics.daily_delivery_metrics order by metric_date desc limit :limit", {"limit": limit})


@router.get("/metrics/delays")
def delays() -> list[dict]:
    return fetch_all(
        """
        select event_id, delivery_id, event_timestamp, estimated_arrival_time, status
        from analytics.fact_delivery_event
        where event_type = 'DELAY_DETECTED'
        order by event_timestamp desc
        limit 100
        """
    )


@router.get("/alerts")
def alerts() -> list[dict]:
    return delays()


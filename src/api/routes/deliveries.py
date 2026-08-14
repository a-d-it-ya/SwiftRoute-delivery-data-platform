from fastapi import APIRouter, HTTPException, Query
from src.api.schemas.responses import DeliveryEvent, DeliverySummary
from src.database.repository import fetch_all, fetch_one

router = APIRouter(tags=["deliveries"])


@router.get("/deliveries", response_model=list[DeliverySummary])
def deliveries(limit: int = Query(100, ge=1, le=1000), status: str | None = None) -> list[dict]:
    where = "where delivery_status = :status" if status else ""
    return fetch_all(f"select * from analytics.fact_delivery {where} order by pickup_timestamp desc limit :limit", {"limit": limit, "status": status})


@router.get("/deliveries/{delivery_id}", response_model=DeliverySummary)
def delivery(delivery_id: str) -> dict:
    row = fetch_one("select * from analytics.fact_delivery where delivery_id = :delivery_id", {"delivery_id": delivery_id})
    if not row:
        raise HTTPException(status_code=404, detail="Delivery not found")
    return row


@router.get("/deliveries/{delivery_id}/events", response_model=list[DeliveryEvent])
def delivery_events(delivery_id: str) -> list[dict]:
    return fetch_all(
        """
        select event_id, delivery_id, event_type, event_timestamp, latitude, longitude, estimated_arrival_time, status
        from analytics.fact_delivery_event
        where delivery_id = :delivery_id
        order by event_timestamp
        """,
        {"delivery_id": delivery_id},
    )


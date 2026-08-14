from fastapi import APIRouter, HTTPException, Query
from src.api.schemas.responses import DriverPerformance
from src.database.repository import fetch_all, fetch_one

router = APIRouter(tags=["drivers"])


@router.get("/drivers", response_model=list[DriverPerformance])
def drivers(limit: int = Query(100, ge=1, le=1000)) -> list[dict]:
    return fetch_all("select * from analytics.driver_performance order by deliveries desc limit :limit", {"limit": limit})


@router.get("/drivers/{driver_id}/performance", response_model=DriverPerformance)
def driver_performance(driver_id: str) -> dict:
    row = fetch_one("select * from analytics.driver_performance where driver_id = :driver_id", {"driver_id": driver_id})
    if not row:
        raise HTTPException(status_code=404, detail="Driver not found")
    return row


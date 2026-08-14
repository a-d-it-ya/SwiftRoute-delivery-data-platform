from fastapi import APIRouter, HTTPException, Query
from src.api.schemas.responses import RoutePerformance
from src.database.repository import fetch_all, fetch_one

router = APIRouter(tags=["routes"])


@router.get("/routes", response_model=list[RoutePerformance])
def routes(limit: int = Query(100, ge=1, le=1000)) -> list[dict]:
    return fetch_all("select * from analytics.route_performance order by delay_rate desc nulls last limit :limit", {"limit": limit})


@router.get("/routes/{route_id}/performance", response_model=RoutePerformance)
def route_performance(route_id: str) -> dict:
    row = fetch_one("select * from analytics.route_performance where route_id = :route_id", {"route_id": route_id})
    if not row:
        raise HTTPException(status_code=404, detail="Route not found")
    return row


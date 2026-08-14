from fastapi import APIRouter
from src.api.schemas.responses import HealthResponse
from src.database.repository import database_now

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", database_time=database_now())


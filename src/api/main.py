import logging
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from src.api.routes import deliveries, drivers, health, metrics, routes
from src.logging_config import configure_logging

configure_logging()
logger = logging.getLogger(__name__)

app = FastAPI(
    title="SwiftRoute Logistics Data Platform API",
    description="Operational and analytical API over the SwiftRoute delivery warehouse.",
    version="1.0.0",
)

app.include_router(health.router)
app.include_router(deliveries.router)
app.include_router(drivers.router)
app.include_router(routes.router)
app.include_router(metrics.router)


@app.exception_handler(SQLAlchemyError)
async def database_exception_handler(request: Request, exc: SQLAlchemyError) -> JSONResponse:
    logger.exception("api_database_error path=%s", request.url.path)
    return JSONResponse(status_code=503, content={"detail": "Database temporarily unavailable"})


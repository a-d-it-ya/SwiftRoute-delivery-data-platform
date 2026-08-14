from datetime import datetime
from typing import Any
from pydantic import BaseModel, Field, ValidationError, field_validator


VALID_EVENT_TYPES = {
    "ORDER_CREATED",
    "PICKUP",
    "IN_TRANSIT",
    "LOCATION_UPDATE",
    "ARRIVED_AT_HUB",
    "OUT_FOR_DELIVERY",
    "DELIVERED",
    "DELAY_DETECTED",
    "CANCELLED",
}

VALID_DELIVERY_STATUSES = {"CREATED", "PICKED_UP", "IN_TRANSIT", "OUT_FOR_DELIVERY", "DELIVERED", "CANCELLED", "LIKELY_DELAYED"}


class DeliveryEventModel(BaseModel):
    event_id: str
    delivery_id: str
    driver_id: str | None = None
    event_type: str
    event_timestamp: datetime
    latitude: float | None = Field(default=None, ge=-90, le=90)
    longitude: float | None = Field(default=None, ge=-180, le=180)
    status: str | None = None
    estimated_arrival_time: datetime | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)

    @field_validator("event_type")
    @classmethod
    def event_type_allowed(cls, value: str) -> str:
        if value not in VALID_EVENT_TYPES:
            raise ValueError(f"invalid event_type {value}")
        return value

    @field_validator("status")
    @classmethod
    def status_allowed(cls, value: str | None) -> str | None:
        if value is not None and value not in VALID_DELIVERY_STATUSES:
            raise ValueError(f"invalid status {value}")
        return value


def validate_delivery_event(event: dict[str, Any]) -> tuple[bool, list[str]]:
    try:
        DeliveryEventModel.model_validate(event)
        return True, []
    except ValidationError as exc:
        return False, [err["msg"] for err in exc.errors()]


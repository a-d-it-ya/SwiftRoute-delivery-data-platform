from datetime import datetime, date
from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    database_time: datetime | None = None


class OverviewMetrics(BaseModel):
    active_deliveries: int
    completed_deliveries: int
    delayed_deliveries: int
    on_time_percentage: float | None
    average_delivery_minutes: float | None
    average_delay_minutes: float | None


class DeliverySummary(BaseModel):
    delivery_id: str
    driver_key: int | None = None
    route_key: int | None = None
    pickup_timestamp: datetime | None = None
    expected_delivery_timestamp: datetime | None = None
    actual_delivery_timestamp: datetime | None = None
    delay_minutes: float | None = None
    is_delayed: bool | None = None
    is_on_time: bool | None = None
    priority: str | None = None
    delivery_status: str | None = None


class DeliveryEvent(BaseModel):
    event_id: str
    delivery_id: str
    event_type: str
    event_timestamp: datetime
    latitude: float | None = None
    longitude: float | None = None
    estimated_arrival_time: datetime | None = None
    status: str | None = None


class DriverPerformance(BaseModel):
    driver_id: str
    driver_name: str
    deliveries: int
    on_time_percentage: float | None
    average_delay_minutes: float | None
    cancellation_rate: float | None


class RoutePerformance(BaseModel):
    route_id: str
    origin_city: str
    destination_city: str
    deliveries: int
    average_delay_minutes: float | None
    delay_rate: float | None
    on_time_percentage: float | None


class DailyMetric(BaseModel):
    metric_date: date
    total_deliveries: int
    completed_deliveries: int
    cancelled_deliveries: int
    delayed_deliveries: int
    on_time_percentage: float | None
    average_delivery_minutes: float | None
    average_delay_minutes: float | None


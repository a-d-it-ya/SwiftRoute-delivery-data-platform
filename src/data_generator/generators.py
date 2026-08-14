import math
import random
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Any
from uuid import uuid4
from faker import Faker

fake = Faker("en_IN")


CITIES = [
    ("Hyderabad", "Telangana", 17.3850, 78.4867),
    ("Bengaluru", "Karnataka", 12.9716, 77.5946),
    ("Chennai", "Tamil Nadu", 13.0827, 80.2707),
    ("Pune", "Maharashtra", 18.5204, 73.8567),
    ("Mumbai", "Maharashtra", 19.0760, 72.8777),
    ("Delhi", "Delhi", 28.7041, 77.1025),
    ("Ahmedabad", "Gujarat", 23.0225, 72.5714),
    ("Kolkata", "West Bengal", 22.5726, 88.3639),
]

VEHICLE_TYPES = [
    ("bike", 20, "petrol"),
    ("van", 500, "diesel"),
    ("ev_van", 420, "electric"),
    ("truck", 3000, "diesel"),
]

PRIORITIES = ["STANDARD", "EXPRESS", "SAME_DAY"]
STATUSES = ["CREATED", "PICKED_UP", "IN_TRANSIT", "OUT_FOR_DELIVERY", "DELIVERED", "CANCELLED"]


@dataclass(frozen=True)
class SyntheticDataset:
    customers: list[dict[str, Any]]
    drivers: list[dict[str, Any]]
    vehicles: list[dict[str, Any]]
    warehouses: list[dict[str, Any]]
    routes: list[dict[str, Any]]
    deliveries: list[dict[str, Any]]
    events: list[dict[str, Any]]


def _utc(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    radius = 6371
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dlon / 2) ** 2
    return round(2 * radius * math.atan2(math.sqrt(a), math.sqrt(1 - a)), 1)


def generate_customers(count: int = 400) -> list[dict[str, Any]]:
    return [
        {
            "customer_id": f"cust_{i:05d}",
            "customer_name": fake.name(),
            "email": fake.unique.email(),
            "city": random.choice(CITIES)[0],
            "state": random.choice(CITIES)[1],
            "created_at": _utc(datetime.now(timezone.utc) - timedelta(days=random.randint(30, 800))),
        }
        for i in range(1, count + 1)
    ]


def generate_vehicles(count: int = 120) -> list[dict[str, Any]]:
    vehicles = []
    for i in range(1, count + 1):
        vehicle_type, capacity, fuel_type = random.choice(VEHICLE_TYPES)
        vehicles.append(
            {
                "vehicle_id": f"veh_{i:04d}",
                "vehicle_type": vehicle_type,
                "capacity": capacity,
                "fuel_type": fuel_type,
            }
        )
    return vehicles


def generate_drivers(vehicles: list[dict[str, Any]], count: int = 100) -> list[dict[str, Any]]:
    drivers = []
    for i in range(1, count + 1):
        city = random.choice(CITIES)
        performance_bias = random.choices([0.75, 1.0, 1.35], weights=[20, 60, 20])[0]
        drivers.append(
            {
                "driver_id": f"drv_{i:04d}",
                "driver_name": fake.name(),
                "vehicle_id": vehicles[(i - 1) % len(vehicles)]["vehicle_id"],
                "vehicle_type": vehicles[(i - 1) % len(vehicles)]["vehicle_type"],
                "home_city": city[0],
                "hire_date": (datetime.now().date() - timedelta(days=random.randint(30, 1800))).isoformat(),
                "performance_bias": performance_bias,
            }
        )
    return drivers


def generate_warehouses() -> list[dict[str, Any]]:
    return [
        {
            "warehouse_id": f"wh_{i:03d}",
            "warehouse_name": f"SwiftRoute {city} Hub",
            "city": city,
            "state": state,
            "latitude": lat,
            "longitude": lon,
        }
        for i, (city, state, lat, lon) in enumerate(CITIES, start=1)
    ]


def generate_routes() -> list[dict[str, Any]]:
    routes = []
    route_no = 1
    for origin in CITIES:
        for destination in CITIES:
            if origin[0] == destination[0]:
                continue
            distance = _haversine_km(origin[2], origin[3], destination[2], destination[3])
            base_minutes = int(distance / 45 * 60) + random.randint(20, 90)
            congestion_factor = 1.25 if destination[0] in {"Mumbai", "Delhi", "Bengaluru"} else 1.0
            routes.append(
                {
                    "route_id": f"rte_{route_no:04d}",
                    "origin_city": origin[0],
                    "destination_city": destination[0],
                    "distance_km": distance,
                    "estimated_duration_minutes": int(base_minutes * congestion_factor),
                    "origin_latitude": origin[2],
                    "origin_longitude": origin[3],
                    "destination_latitude": destination[2],
                    "destination_longitude": destination[3],
                    "congestion_factor": congestion_factor,
                }
            )
            route_no += 1
    return routes


def _delay_minutes(pickup_time: datetime, route: dict[str, Any], driver: dict[str, Any], priority: str) -> int:
    peak = pickup_time.hour in {8, 9, 17, 18, 19}
    weekend = pickup_time.weekday() >= 5
    city_penalty = 18 if route["destination_city"] in {"Mumbai", "Delhi", "Bengaluru"} else 5
    weather_penalty = random.choices([0, 20, 45], weights=[82, 14, 4])[0]
    priority_buffer = -12 if priority == "EXPRESS" else 0
    raw = random.gauss(8, 18) + (22 if peak else 0) + (10 if weekend else 0) + city_penalty + weather_penalty
    return max(int(raw * driver.get("performance_bias", 1.0) + priority_buffer), -20)


def generate_deliveries_and_events(
    customers: list[dict[str, Any]],
    drivers: list[dict[str, Any]],
    vehicles: list[dict[str, Any]],
    routes: list[dict[str, Any]],
    days: int = 30,
    deliveries_per_day: int = 120,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    deliveries: list[dict[str, Any]] = []
    events: list[dict[str, Any]] = []
    start = datetime.now(timezone.utc) - timedelta(days=days)
    total = max(days * deliveries_per_day, 1)
    for i in range(1, total + 1):
        route = random.choice(routes)
        driver = random.choice(drivers)
        customer = random.choice(customers)
        vehicle = next(v for v in vehicles if v["vehicle_id"] == driver["vehicle_id"])
        day_offset = random.randint(0, days - 1)
        pickup_time = start + timedelta(days=day_offset, hours=random.randint(6, 21), minutes=random.randint(0, 59))
        priority = random.choices(PRIORITIES, weights=[68, 22, 10])[0]
        expected = pickup_time + timedelta(minutes=route["estimated_duration_minutes"])
        delay = _delay_minutes(pickup_time, route, driver, priority)
        cancelled = random.random() < (0.035 if priority == "STANDARD" else 0.018)
        actual = None if cancelled else expected + timedelta(minutes=delay)
        status = "CANCELLED" if cancelled else "DELIVERED"
        delivery_id = f"del_{i:07d}"
        deliveries.append(
            {
                "delivery_id": delivery_id,
                "customer_id": customer["customer_id"],
                "driver_id": driver["driver_id"],
                "vehicle_id": vehicle["vehicle_id"],
                "route_id": route["route_id"],
                "pickup_time": _utc(pickup_time),
                "expected_delivery_time": _utc(expected),
                "actual_delivery_time": _utc(actual) if actual else None,
                "delivery_status": status,
                "package_weight_kg": round(random.uniform(0.2, min(vehicle["capacity"], 80)), 2),
                "priority": priority,
            }
        )
        events.extend(generate_event_lifecycle(delivery_id, driver["driver_id"], route, pickup_time, expected, actual, cancelled))
    return deliveries, sorted(events, key=lambda event: event["event_timestamp"])


def generate_event_lifecycle(
    delivery_id: str,
    driver_id: str,
    route: dict[str, Any],
    pickup_time: datetime,
    expected: datetime,
    actual: datetime | None,
    cancelled: bool = False,
) -> list[dict[str, Any]]:
    lifecycle = [("ORDER_CREATED", -40, "CREATED"), ("PICKUP", 0, "PICKED_UP"), ("IN_TRANSIT", 15, "IN_TRANSIT")]
    if cancelled:
        lifecycle.append(("CANCELLED", random.randint(20, 80), "CANCELLED"))
    else:
        lifecycle.extend([("LOCATION_UPDATE", 40, "IN_TRANSIT"), ("OUT_FOR_DELIVERY", 70, "OUT_FOR_DELIVERY"), ("DELIVERED", 100, "DELIVERED")])
    events: list[dict[str, Any]] = []
    end_time = actual or expected
    duration = max((end_time - pickup_time).total_seconds() / 60, 1)
    for event_type, minute, status in lifecycle:
        event_time = pickup_time + timedelta(minutes=minute if minute <= 70 else duration)
        if minute == -40:
            event_time = pickup_time - timedelta(minutes=40)
        progress = 0 if minute <= 0 else min(max(minute / max(duration, 1), 0), 1)
        lat = route["origin_latitude"] + (route["destination_latitude"] - route["origin_latitude"]) * progress + random.uniform(-0.03, 0.03)
        lon = route["origin_longitude"] + (route["destination_longitude"] - route["origin_longitude"]) * progress + random.uniform(-0.03, 0.03)
        eta_minutes = route["estimated_duration_minutes"] - min(minute, route["estimated_duration_minutes"])
        traffic_push = random.choice([0, 0, 0, 15, 30]) if event_type in {"LOCATION_UPDATE", "OUT_FOR_DELIVERY"} else 0
        eta = event_time + timedelta(minutes=max(eta_minutes, 0) + traffic_push)
        event = {
            "event_id": f"evt_{uuid4().hex}",
            "delivery_id": delivery_id,
            "driver_id": driver_id,
            "event_type": event_type,
            "event_timestamp": _utc(event_time),
            "latitude": round(lat, 6),
            "longitude": round(lon, 6),
            "status": status,
            "estimated_arrival_time": _utc(eta),
            "metadata": {"route_id": route["route_id"], "origin_city": route["origin_city"], "destination_city": route["destination_city"]},
        }
        events.append(event)
        if event_type in {"LOCATION_UPDATE", "OUT_FOR_DELIVERY"} and eta > expected:
            delay = int((eta - expected).total_seconds() // 60)
            events.append(
                {
                    "event_id": f"evt_delay_{uuid4().hex}",
                    "delivery_id": delivery_id,
                    "driver_id": driver_id,
                    "event_type": "DELAY_DETECTED",
                    "event_timestamp": _utc(event_time + timedelta(seconds=5)),
                    "latitude": round(lat, 6),
                    "longitude": round(lon, 6),
                    "status": "LIKELY_DELAYED",
                    "estimated_arrival_time": _utc(eta),
                    "metadata": {"route_id": route["route_id"], "expected_delivery_time": _utc(expected), "delay_minutes": delay},
                }
            )
    return events


def generate_dataset(days: int = 30, deliveries_per_day: int = 120) -> SyntheticDataset:
    vehicles = generate_vehicles()
    drivers = generate_drivers(vehicles)
    customers = generate_customers()
    warehouses = generate_warehouses()
    routes = generate_routes()
    deliveries, events = generate_deliveries_and_events(customers, drivers, vehicles, routes, days, deliveries_per_day)
    return SyntheticDataset(customers, drivers, vehicles, warehouses, routes, deliveries, events)


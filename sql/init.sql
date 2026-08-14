create schema if not exists raw;
create schema if not exists staging;
create schema if not exists analytics;

create table if not exists raw.customers (
    customer_id text primary key,
    customer_name text not null,
    email text not null,
    city text not null,
    state text not null,
    created_at timestamptz not null
);

create table if not exists raw.vehicles (
    vehicle_id text primary key,
    vehicle_type text not null,
    capacity numeric not null,
    fuel_type text not null
);

create table if not exists raw.drivers (
    driver_id text primary key,
    driver_name text not null,
    vehicle_id text not null references raw.vehicles(vehicle_id),
    vehicle_type text not null,
    home_city text not null,
    hire_date date not null,
    performance_bias numeric default 1.0
);

create table if not exists raw.warehouses (
    warehouse_id text primary key,
    warehouse_name text not null,
    city text not null,
    state text not null,
    latitude numeric not null,
    longitude numeric not null
);

create table if not exists raw.routes (
    route_id text primary key,
    origin_city text not null,
    destination_city text not null,
    distance_km numeric not null,
    estimated_duration_minutes int not null,
    origin_latitude numeric,
    origin_longitude numeric,
    destination_latitude numeric,
    destination_longitude numeric,
    congestion_factor numeric default 1.0
);

create table if not exists raw.deliveries (
    delivery_id text primary key,
    customer_id text not null references raw.customers(customer_id),
    driver_id text not null references raw.drivers(driver_id),
    vehicle_id text not null references raw.vehicles(vehicle_id),
    route_id text not null references raw.routes(route_id),
    pickup_time timestamptz not null,
    expected_delivery_time timestamptz not null,
    actual_delivery_time timestamptz,
    delivery_status text not null,
    package_weight_kg numeric not null,
    priority text not null
);

create table if not exists raw.delivery_events (
    event_id text primary key,
    delivery_id text not null,
    driver_id text,
    event_type text not null,
    event_timestamp timestamptz not null,
    latitude numeric,
    longitude numeric,
    status text,
    estimated_arrival_time timestamptz,
    payload jsonb not null,
    ingested_at timestamptz not null default now()
);

create table if not exists analytics.daily_kpis (
    metric_date date primary key,
    total_deliveries int not null,
    completed_deliveries int not null,
    cancelled_deliveries int not null,
    delayed_deliveries int not null,
    on_time_percentage numeric,
    average_delivery_minutes numeric,
    average_delay_minutes numeric,
    calculated_at timestamptz not null default now()
);


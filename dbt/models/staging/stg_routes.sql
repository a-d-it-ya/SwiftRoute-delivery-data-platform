select
    route_id,
    origin_city,
    destination_city,
    distance_km,
    estimated_duration_minutes,
    origin_latitude,
    origin_longitude,
    destination_latitude,
    destination_longitude,
    coalesce(congestion_factor, 1.0) as congestion_factor
from {{ source('raw', 'routes') }}


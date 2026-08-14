select
    vehicle_id,
    vehicle_type,
    capacity,
    fuel_type
from {{ source('raw', 'vehicles') }}


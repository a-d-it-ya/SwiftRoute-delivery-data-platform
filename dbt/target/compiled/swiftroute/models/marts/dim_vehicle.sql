select
    row_number() over (order by vehicle_id) as vehicle_key,
    vehicle_id,
    vehicle_type,
    capacity,
    fuel_type
from "swiftroute"."staging"."stg_vehicles"
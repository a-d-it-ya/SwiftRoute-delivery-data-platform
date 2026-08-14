
  
    

  create  table "swiftroute"."analytics"."dim_route__dbt_tmp"
  
  
    as
  
  (
    select
    row_number() over (order by route_id) as route_key,
    route_id,
    origin_city,
    destination_city,
    distance_km,
    estimated_duration_minutes,
    origin_latitude,
    origin_longitude,
    destination_latitude,
    destination_longitude,
    congestion_factor
from "swiftroute"."staging"."stg_routes"
  );
  
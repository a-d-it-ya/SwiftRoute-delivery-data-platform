
  create view "swiftroute"."staging"."stg_deliveries__dbt_tmp"
    
    
  as (
    select
    delivery_id,
    customer_id,
    driver_id,
    vehicle_id,
    route_id,
    pickup_time,
    expected_delivery_time,
    actual_delivery_time,
    delivery_status,
    package_weight_kg,
    priority
from "swiftroute"."raw"."deliveries"
  );
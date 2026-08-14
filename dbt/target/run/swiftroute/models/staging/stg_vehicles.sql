
  create view "swiftroute"."staging"."stg_vehicles__dbt_tmp"
    
    
  as (
    select
    vehicle_id,
    vehicle_type,
    capacity,
    fuel_type
from "swiftroute"."raw"."vehicles"
  );

  create view "swiftroute"."staging"."stg_drivers__dbt_tmp"
    
    
  as (
    select
    driver_id,
    driver_name,
    vehicle_id,
    vehicle_type,
    home_city,
    hire_date,
    coalesce(performance_bias, 1.0) as performance_bias
from "swiftroute"."raw"."drivers"
  );
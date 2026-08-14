
  
    

  create  table "swiftroute"."analytics"."dim_driver__dbt_tmp"
  
  
    as
  
  (
    select
    row_number() over (order by driver_id) as driver_key,
    driver_id,
    driver_name,
    vehicle_id,
    vehicle_type,
    home_city,
    hire_date,
    performance_bias
from "swiftroute"."staging"."stg_drivers"
  );
  

  
    

  create  table "swiftroute"."analytics"."dim_location__dbt_tmp"
  
  
    as
  
  (
    select
    row_number() over (order by city, state) as location_key,
    city,
    state,
    avg(latitude) as latitude,
    avg(longitude) as longitude
from "swiftroute"."raw"."warehouses"
group by city, state
  );
  
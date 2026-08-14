
  create view "swiftroute"."staging"."stg_delivery_events__dbt_tmp"
    
    
  as (
    select
    event_id,
    delivery_id,
    driver_id,
    event_type,
    event_timestamp,
    latitude,
    longitude,
    status,
    estimated_arrival_time,
    payload,
    ingested_at
from "swiftroute"."raw"."delivery_events"
where latitude between -90 and 90
  and longitude between -180 and 180
  );
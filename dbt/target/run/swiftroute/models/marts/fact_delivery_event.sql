
  
    

  create  table "swiftroute"."analytics"."fact_delivery_event__dbt_tmp"
  
  
    as
  
  (
    select
    e.event_id,
    e.delivery_id,
    dr.driver_key,
    r.route_key,
    e.event_type,
    e.event_timestamp,
    e.latitude,
    e.longitude,
    e.estimated_arrival_time,
    e.status
from "swiftroute"."staging"."stg_delivery_events" e
left join "swiftroute"."staging"."stg_deliveries" d using (delivery_id)
left join "swiftroute"."analytics"."dim_driver" dr on e.driver_id = dr.driver_id
left join "swiftroute"."analytics"."dim_route" r on d.route_id = r.route_id
  );
  
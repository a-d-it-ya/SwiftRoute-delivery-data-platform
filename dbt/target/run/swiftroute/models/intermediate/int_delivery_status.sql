
  create view "swiftroute"."staging"."int_delivery_status__dbt_tmp"
    
    
  as (
    select
    delivery_id,
    max(event_timestamp) as latest_event_timestamp,
    (array_agg(status order by event_timestamp desc))[1] as latest_status,
    bool_or(event_type = 'DELAY_DETECTED') as has_delay_alert,
    max(estimated_arrival_time) as latest_estimated_arrival_time
from "swiftroute"."staging"."stg_delivery_events"
group by delivery_id
  );

  create view "swiftroute"."staging"."int_delivery_metrics__dbt_tmp"
    
    
  as (
    select
    d.*,
    extract(epoch from (actual_delivery_time - pickup_time)) / 60.0 as delivery_duration_minutes,
    greatest(extract(epoch from (coalesce(actual_delivery_time, expected_delivery_time) - expected_delivery_time)) / 60.0, 0) as delay_minutes,
    case when actual_delivery_time > expected_delivery_time then true else false end as is_delayed,
    case when actual_delivery_time <= expected_delivery_time and delivery_status = 'DELIVERED' then true else false end as is_on_time
from "swiftroute"."staging"."stg_deliveries" d
  );
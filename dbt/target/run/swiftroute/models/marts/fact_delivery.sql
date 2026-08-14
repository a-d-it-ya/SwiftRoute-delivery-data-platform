
  
    

  create  table "swiftroute"."analytics"."fact_delivery__dbt_tmp"
  
  
    as
  
  (
    select
    d.delivery_id,
    c.customer_key,
    dr.driver_key,
    v.vehicle_key,
    r.route_key,
    to_char(d.pickup_time::date, 'YYYYMMDD')::int as pickup_date_key,
    d.pickup_time as pickup_timestamp,
    d.expected_delivery_time as expected_delivery_timestamp,
    d.actual_delivery_time as actual_delivery_timestamp,
    d.delivery_duration_minutes,
    d.delay_minutes,
    d.is_delayed,
    d.is_on_time,
    d.package_weight_kg,
    d.priority,
    coalesce(s.latest_status, d.delivery_status) as delivery_status
from "swiftroute"."staging"."int_delivery_metrics" d
join "swiftroute"."analytics"."dim_customer" c on d.customer_id = c.customer_id
join "swiftroute"."analytics"."dim_driver" dr on d.driver_id = dr.driver_id
join "swiftroute"."analytics"."dim_vehicle" v on d.vehicle_id = v.vehicle_id
join "swiftroute"."analytics"."dim_route" r on d.route_id = r.route_id
left join "swiftroute"."staging"."int_delivery_status" s on d.delivery_id = s.delivery_id
  );
  
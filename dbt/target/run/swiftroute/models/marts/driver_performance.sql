
  
    

  create  table "swiftroute"."analytics"."driver_performance__dbt_tmp"
  
  
    as
  
  (
    select
    dr.driver_id,
    dr.driver_name,
    count(*) as deliveries,
    round(100.0 * avg(case when f.is_on_time then 1 else 0 end), 2) as on_time_percentage,
    round(avg(f.delay_minutes), 2) as average_delay_minutes,
    round(100.0 * avg(case when f.delivery_status = 'CANCELLED' then 1 else 0 end), 2) as cancellation_rate
from "swiftroute"."analytics"."fact_delivery" f
join "swiftroute"."analytics"."dim_driver" dr using (driver_key)
group by dr.driver_id, dr.driver_name
  );
  
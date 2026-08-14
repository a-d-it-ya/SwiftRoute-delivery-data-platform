
  
    

  create  table "swiftroute"."analytics"."daily_delivery_metrics__dbt_tmp"
  
  
    as
  
  (
    select
    pickup_timestamp::date as metric_date,
    count(*) as total_deliveries,
    count(*) filter (where delivery_status = 'DELIVERED') as completed_deliveries,
    count(*) filter (where delivery_status = 'CANCELLED') as cancelled_deliveries,
    count(*) filter (where is_delayed) as delayed_deliveries,
    round(100.0 * avg(case when is_on_time then 1 else 0 end), 2) as on_time_percentage,
    round(avg(delivery_duration_minutes), 2) as average_delivery_minutes,
    round(avg(delay_minutes), 2) as average_delay_minutes
from "swiftroute"."analytics"."fact_delivery"
group by pickup_timestamp::date
  );
  
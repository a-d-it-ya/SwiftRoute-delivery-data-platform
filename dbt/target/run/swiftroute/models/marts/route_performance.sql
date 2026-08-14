
  
    

  create  table "swiftroute"."analytics"."route_performance__dbt_tmp"
  
  
    as
  
  (
    select
    r.route_id,
    r.origin_city,
    r.destination_city,
    count(*) as deliveries,
    round(avg(f.delay_minutes), 2) as average_delay_minutes,
    round(100.0 * avg(case when f.is_delayed then 1 else 0 end), 2) as delay_rate,
    round(100.0 * avg(case when f.is_on_time then 1 else 0 end), 2) as on_time_percentage
from "swiftroute"."analytics"."fact_delivery" f
join "swiftroute"."analytics"."dim_route" r using (route_key)
group by r.route_id, r.origin_city, r.destination_city
  );
  
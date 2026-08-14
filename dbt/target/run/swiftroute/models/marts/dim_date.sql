
  
    

  create  table "swiftroute"."analytics"."dim_date__dbt_tmp"
  
  
    as
  
  (
    select
    to_char(d::date, 'YYYYMMDD')::int as date_key,
    d::date as date_day,
    extract(year from d)::int as year,
    extract(month from d)::int as month,
    extract(day from d)::int as day,
    extract(dow from d)::int as day_of_week,
    case when extract(dow from d) in (0, 6) then true else false end as is_weekend
from generate_series(current_date - interval '2 years', current_date + interval '30 days', interval '1 day') d
  );
  
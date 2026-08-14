
  create view "swiftroute"."staging"."stg_customers__dbt_tmp"
    
    
  as (
    select
    customer_id,
    customer_name,
    lower(email) as email,
    city,
    state,
    created_at
from "swiftroute"."raw"."customers"
  );
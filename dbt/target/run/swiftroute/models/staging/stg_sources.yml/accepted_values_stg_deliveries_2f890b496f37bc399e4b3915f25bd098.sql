select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    

with all_values as (

    select
        delivery_status as value_field,
        count(*) as n_records

    from "swiftroute"."staging"."stg_deliveries"
    group by delivery_status

)

select *
from all_values
where value_field not in (
    'CREATED','PICKED_UP','IN_TRANSIT','OUT_FOR_DELIVERY','DELIVERED','CANCELLED'
)



      
    ) dbt_internal_test
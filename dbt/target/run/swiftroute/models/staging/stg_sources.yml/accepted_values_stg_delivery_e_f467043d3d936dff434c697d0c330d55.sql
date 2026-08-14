select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    

with all_values as (

    select
        event_type as value_field,
        count(*) as n_records

    from "swiftroute"."staging"."stg_delivery_events"
    group by event_type

)

select *
from all_values
where value_field not in (
    'ORDER_CREATED','PICKUP','IN_TRANSIT','LOCATION_UPDATE','ARRIVED_AT_HUB','OUT_FOR_DELIVERY','DELIVERED','DELAY_DETECTED','CANCELLED'
)



      
    ) dbt_internal_test
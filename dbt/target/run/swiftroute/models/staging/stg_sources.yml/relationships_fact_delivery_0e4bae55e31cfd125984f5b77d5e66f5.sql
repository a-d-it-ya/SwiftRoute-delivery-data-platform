select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    

with child as (
    select driver_key as from_field
    from "swiftroute"."analytics"."fact_delivery"
    where driver_key is not null
),

parent as (
    select driver_key as to_field
    from "swiftroute"."analytics"."dim_driver"
)

select
    from_field

from child
left join parent
    on child.from_field = parent.to_field

where parent.to_field is null



      
    ) dbt_internal_test
select
    row_number() over (order by city, state) as location_key,
    city,
    state,
    avg(latitude) as latitude,
    avg(longitude) as longitude
from {{ source('raw', 'warehouses') }}
group by city, state


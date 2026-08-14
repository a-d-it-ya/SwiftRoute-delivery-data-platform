select
    e.event_id,
    e.delivery_id,
    dr.driver_key,
    r.route_key,
    e.event_type,
    e.event_timestamp,
    e.latitude,
    e.longitude,
    e.estimated_arrival_time,
    e.status
from {{ ref('stg_delivery_events') }} e
left join {{ ref('stg_deliveries') }} d using (delivery_id)
left join {{ ref('dim_driver') }} dr on e.driver_id = dr.driver_id
left join {{ ref('dim_route') }} r on d.route_id = r.route_id


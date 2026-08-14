create index if not exists idx_raw_delivery_events_delivery_id on raw.delivery_events(delivery_id);
create index if not exists idx_raw_delivery_events_timestamp on raw.delivery_events(event_timestamp);
create index if not exists idx_raw_delivery_events_type on raw.delivery_events(event_type);
create index if not exists idx_raw_deliveries_driver on raw.deliveries(driver_id);
create index if not exists idx_raw_deliveries_route on raw.deliveries(route_id);
create index if not exists idx_raw_deliveries_pickup on raw.deliveries(pickup_time);


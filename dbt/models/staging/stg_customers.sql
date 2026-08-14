select
    customer_id,
    customer_name,
    lower(email) as email,
    city,
    state,
    created_at
from {{ source('raw', 'customers') }}


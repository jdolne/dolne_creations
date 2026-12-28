{{
    config(
        materialized='incremental',
        incremental_strategy = 'merge', 
        unique_key = ['property_id','listing_id'],
        incremental_predicates = ["DBT_INTERNAL_DEST.last_sale_date >= timestamp_sub(current_timestamp(), interval 7 day)"],
    )
}}

{# If the listing_id is the same, than the data should probably be overwritten rather than appended as a new sale. #}

with src_houses_sold_seven_days as (
    SELECT *
    FROM {{ ref('src_houses_sold_seven_days')}}
)

Select
    src_houses_sold_seven_days.property_id
    , src_houses_sold_seven_days.listing_id
    , src_houses_sold_seven_days.mls_id
    , src_houses_sold_seven_days.listing_url
    , src_houses_sold_seven_days.data_source_id
    , src_houses_sold_seven_days.new_construction
    , src_houses_sold_seven_days.property_type
    , src_houses_sold_seven_days.last_sale_date
    , src_houses_sold_seven_days.beds
    , src_houses_sold_seven_days.baths
    , src_houses_sold_seven_days.price
    , src_houses_sold_seven_days.square_footage
    , src_houses_sold_seven_days.listing_date
    , cast(src_houses_sold_seven_days.year_built as int) as year_built
    , src_houses_sold_seven_days.lot_size
    , src_houses_sold_seven_days.hoa_dues
    , cast(src_houses_sold_seven_days.full_baths as int) as full_baths
    , src_houses_sold_seven_days.partial_baths
    , src_houses_sold_seven_days.latitude
    , src_houses_sold_seven_days.longitude
    , src_houses_sold_seven_days.street_address
    , src_houses_sold_seven_days.possibly_the_apartment_number_if_multiple_units
    , src_houses_sold_seven_days.city
    , src_houses_sold_seven_days.state_id
    , src_houses_sold_seven_days.zip
    , src_houses_sold_seven_days.service_policy_id
    , current_timestamp() as updated_at
from src_houses_sold_seven_days
{% if is_incremental() %}
left join {{ this }} as existing_data
    on src_houses_sold_seven_days.property_id = existing_data.property_id and src_houses_sold_seven_days.listing_id = existing_data.listing_id
where existing_data.property_id is null or src_houses_sold_seven_days.price != existing_data.price 
{% endif %}


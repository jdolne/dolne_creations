Select
    property_id
    , listing_id
    , mls_id
    , listing_url
    , data_source_id
    , new_construction
    , property_type
    , last_sale_date
    , beds
    , baths
    , price
    , square_footage
    , listing_date
    , year_built
    , lot_size
    , hoa_dues
    , full_baths
    , partial_baths
    , latitude
    , longitude
    , street_address
    , possibly_the_apartment_number_if_multiple_units
    , city
    , state_id
    , zip
    , service_policy_id
from {{ source("dc_housing_project_raw_data", "raw_houses_sold_seven_days")}}
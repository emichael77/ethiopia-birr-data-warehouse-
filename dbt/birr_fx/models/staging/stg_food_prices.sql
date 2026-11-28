with source as (

    select * from {{ source('raw', 'food_prices')}}

),

cleaned as(

    select
        cast(price_date as date)   as price_month,

        cast("Open"  as numeric)                    as food_index_open,
        cast("High"  as numeric)                    as food_index_high,
        cast("Low"   as numeric)                    as food_index_low,
        cast("Close" as numeric)                    as food_index_close,

        -- percentage change vs same month last year; '' for the first year → null
        cast(nullif("Inflation", '') as numeric)    as food_inflation_pct
    from source
    where "ISO3" = 'ETH'

)

select * from cleaned
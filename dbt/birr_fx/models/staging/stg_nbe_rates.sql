with source as (

    select * from {{ source('raw', 'nbe_rates')}}

),

cleaned as (

    select
        cast (date as date)   as rate_date,
        quote  as currency_code,
        cast (rate as numeric)   as foreign_per_birr,
        1/ cast(rate as numeric)  as birr_per_foreign
    
    from source
    where quote <> 'ETB'
        and rate > 0

)

select * from cleaned
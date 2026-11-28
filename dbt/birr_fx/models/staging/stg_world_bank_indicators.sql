
with source as (

    select * from {{ source('raw', 'world_bank_indicators')}}

),

cleaned as (

    select
        cast(date as integer)  as year,
        indicator_id,
        indicator_value  as indicator_name,

        case indicator_id
            when 'FP.CPI.TOTL.ZG'    then 'inflation_pct'
            when 'PA.NUS.FCRF'       then 'official_birr_per_usd'
            when 'BX.TRF.PWKR.CD.DT' then 'remittances_usd'
        end   as indicator_short,

        cast(value as numeric)  as value
        from source
        where value is not null
)

select * from cleaned
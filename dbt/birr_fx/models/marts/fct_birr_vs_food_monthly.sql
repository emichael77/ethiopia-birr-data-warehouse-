
with usd_daily as (

    select rate_date, birr_per_foreign as birr_per_usd
    from {{ ref('stg_nbe_rates')}}
    where currency_code = 'USD'

),

usd_monthly as (

    select
        cast (date_trunc('month', rate_date) as date)  as month,
        avg(birr_per_usd) as avg_birr_per_usd 

    from usd_daily
    group by 1

),

food as (

    select price_month as month,  food_index_close, food_inflation_pct
    from {{ ref('stg_food_prices')}}

),

joined as (

    select
        u.month,
        u.avg_birr_per_usd,
        f.food_index_close,
        f.food_inflation_pct
    from usd_monthly u
    inner join food f
        on f.month = u.month

)

select
    month,
    round (avg_birr_per_usd, 2) as avg_birr_per_usd,
    food_index_close,
    food_inflation_pct,
    round(100 * (avg_birr_per_usd / first_value(avg_birr_per_usd) over (order by month) - 1), 1) as usd_change_since_start_pct,
    round(100 * (food_index_close / first_value(food_index_close) over (order by month) - 1), 1) as food_change_since_start_pct
from joined
order by month
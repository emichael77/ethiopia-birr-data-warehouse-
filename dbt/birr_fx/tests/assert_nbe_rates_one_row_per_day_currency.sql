select 
    rate_date,
    currency_code,
    count(*) as n
from {{ ref('stg_nbe_rates')}}
group by rate_date, currency_code
having count(*) > 1

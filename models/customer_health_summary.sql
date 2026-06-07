with won_amounts as (
    select
        customer_id,
        sum(amount) as total_won_amount
    from {{ ref('stg_opportunities') }}
    where stage = '受注'
    group by customer_id
),

usage_amounts as (
    select
        customer_id,
        sum(usage_amount) as total_usage_amount
    from {{ ref('stg_monthly_usage') }}
    group by customer_id
),

ticket_counts as (
    select
        customer_id,
        count(*) as high_priority_tickets
    from {{ ref('stg_support_tickets') }}
    where priority in ('高', '緊急')
    group by customer_id
)

select
    c.customer_id,
    c.customer_name,
    c.industry,
    coalesce(w.total_won_amount, 0) as total_won_amount,
    coalesce(u.total_usage_amount, 0) as total_usage_amount,
    coalesce(t.high_priority_tickets, 0) as high_priority_tickets,
    case
        when coalesce(t.high_priority_tickets, 0) >= 2 then '要ケア'
        when coalesce(t.high_priority_tickets, 0) = 1 then '様子見'
        else '元気'
    end as health_label
from {{ ref('stg_customers') }} as c
left join won_amounts as w on c.customer_id = w.customer_id
left join usage_amounts as u on c.customer_id = u.customer_id
left join ticket_counts as t on c.customer_id = t.customer_id

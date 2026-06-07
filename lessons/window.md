# WINDOW: 集計のその先へ

## window_01 業種内の受注金額ランキング

受注済み商談を顧客ごとに合計し、業種ごとのランキングを出してください。

期待する列:

- `industry`
- `customer_name`
- `won_amount`
- `industry_rank`

## window_02 前月からの利用額増減

`monthly_usage` で、顧客ごとに前月からの利用額差分を出してください。

期待する列:

- `customer_id`
- `usage_month`
- `usage_amount`
- `diff_from_previous_month`

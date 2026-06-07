# CASE: もう怖くない、分類の時間です

## case_01 商談金額をサイズ分類

`opportunities` の商談を金額で分類してください。

- 500万円以上: `大型`
- 200万円以上500万円未満: `中型`
- 200万円未満: `小型`

期待する列:

- `opportunity_id`
- `opportunity_name`
- `amount`
- `deal_size`

## case_02 顧客ヘルスをざっくり判定

`support_tickets` のうち `priority` が `高` または `緊急` の件数で顧客を分類してください。

- 2件以上: `要ケア`
- 1件: `様子見`
- 0件: `元気`

期待する列:

- `customer_name`
- `high_priority_tickets`
- `health_label`

# BASIC: まずは営業データを見ていこう

## basic_01 業種別の顧客数

`customers` から業種ごとの顧客数を出してください。

期待する列:

- `industry`
- `customer_count`

並び順は `customer_count` の降順、同数なら `industry` の昇順です。

## basic_02 担当者別の受注金額

`opportunities` と `sales_reps` をJOINして、受注済み商談だけの担当者別合計金額を出してください。

期待する列:

- `rep_name`
- `won_amount`

## basic_03 月次利用額が大きい顧客

`monthly_usage` を顧客ごとに合計し、顧客名つきで上位5社を出してください。

期待する列:

- `customer_name`
- `total_usage_amount`

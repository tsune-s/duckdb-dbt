# DBT: 長いSQLを育てる感覚をつかむ

## dbt_01 dbtモデルの顧客別サマリを確認

先に dbt を実行してください。

```bash
uv run dbt run --profiles-dir .
```

`customer_health_summary` から顧客別サマリを出してください。

期待する列:

- `customer_name`
- `industry`
- `total_won_amount`
- `total_usage_amount`
- `high_priority_tickets`
- `health_label`

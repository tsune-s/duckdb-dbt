# DuckDB + dbt 法人ソリューション営業 SQL クエスト

疲れた営業現場に、ちょっとだけテンション高めの SQL 修行場を用意しました。

このリポジトリは、DuckDB を使って法人ソリューション営業っぽい架空データを集計しながら、SQL と dbt の雰囲気をつかむ学習環境です。対象は `CTE` やウィンドウ関数を少し書ける人。`CASE` はここで仲良くなっていきます。

## はじめかた

```bash
uv sync
uv run pval setup
uv run pval basic
```

課題 SQL は `answers/` に書きます。最初は穴埋め用のファイルが入っているので、そこを書き換えて採点してください。

```bash
uv run pval basic
uv run pval case
uv run pval window
uv run pval dbt
```

全部まとめて確認したいとき:

```bash
uv run pval all
```

## データの世界観

架空の法人ソリューション営業部門です。顧客企業、商談、月次利用、営業担当、サポートチケットを集計します。

- `customers`: 顧客企業
- `sales_reps`: 営業担当
- `opportunities`: 商談
- `monthly_usage`: 月次の利用金額やID数
- `support_tickets`: サポート問い合わせ

DuckDB のDBは `data/sales_quest.duckdb` に作られます。

## 課題

| コマンド | テーマ |
| --- | --- |
| `uv run pval basic` | 集計、JOIN、CTE |
| `uv run pval case` | CASEで商談や顧客を分類 |
| `uv run pval window` | ウィンドウ関数でランキングと前月比較 |
| `uv run pval dbt` | dbtでモデルを作って便利さを体験 |

問題文は [lessons](./lessons) にあります。

## dbt 体験

まずDBを作ってから、dbtを実行します。

```bash
uv run pval setup
uv run dbt run --profiles-dir .
uv run pval dbt
```

`models/` のSQLがテーブル/ビューとして組み立てられるのを見て、「毎回長いSQLを手で流すより便利じゃん」と感じてもらえれば勝ちです。

## 注意

この教材の会社名、部署、顧客、商談、数値はすべて架空です。実在の会社や案件情報は含みません。

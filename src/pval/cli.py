from __future__ import annotations

import sys
from pathlib import Path

import click
import duckdb


ROOT = Path(__file__).resolve().parents[2]
DB_PATH = ROOT / "data" / "sales_quest.duckdb"


LESSONS = {
    "basic": [
        {
            "id": "basic_01",
            "title": "業種別の顧客数",
            "answer": ROOT / "answers" / "basic_01.sql",
            "expected": """
                select industry, count(*) as customer_count
                from customers
                group by industry
                order by customer_count desc, industry
            """,
        },
        {
            "id": "basic_02",
            "title": "担当者別の受注金額",
            "answer": ROOT / "answers" / "basic_02.sql",
            "expected": """
                select
                    r.rep_name,
                    sum(o.amount) as won_amount
                from opportunities as o
                join sales_reps as r on o.rep_id = r.rep_id
                where o.stage = '受注'
                group by r.rep_name
                order by won_amount desc, r.rep_name
            """,
        },
        {
            "id": "basic_03",
            "title": "月次利用額が大きい顧客",
            "answer": ROOT / "answers" / "basic_03.sql",
            "expected": """
                with usage_by_customer as (
                    select customer_id, sum(usage_amount) as total_usage_amount
                    from monthly_usage
                    group by customer_id
                )
                select c.customer_name, u.total_usage_amount
                from usage_by_customer as u
                join customers as c on u.customer_id = c.customer_id
                order by u.total_usage_amount desc, c.customer_name
                limit 5
            """,
        },
    ],
    "case": [
        {
            "id": "case_01",
            "title": "商談金額をサイズ分類",
            "answer": ROOT / "answers" / "case_01.sql",
            "expected": """
                select
                    opportunity_id,
                    opportunity_name,
                    amount,
                    case
                        when amount >= 5000000 then '大型'
                        when amount >= 2000000 then '中型'
                        else '小型'
                    end as deal_size
                from opportunities
                order by opportunity_id
            """,
        },
        {
            "id": "case_02",
            "title": "顧客ヘルスをざっくり判定",
            "answer": ROOT / "answers" / "case_02.sql",
            "expected": """
                with ticket_counts as (
                    select customer_id, count(*) as ticket_count
                    from support_tickets
                    where priority in ('高', '緊急')
                    group by customer_id
                )
                select
                    c.customer_name,
                    coalesce(t.ticket_count, 0) as high_priority_tickets,
                    case
                        when coalesce(t.ticket_count, 0) >= 2 then '要ケア'
                        when coalesce(t.ticket_count, 0) = 1 then '様子見'
                        else '元気'
                    end as health_label
                from customers as c
                left join ticket_counts as t on c.customer_id = t.customer_id
                order by high_priority_tickets desc, c.customer_name
            """,
        },
    ],
    "window": [
        {
            "id": "window_01",
            "title": "業種内の受注金額ランキング",
            "answer": ROOT / "answers" / "window_01.sql",
            "expected": """
                with won as (
                    select
                        c.industry,
                        c.customer_name,
                        sum(o.amount) as won_amount
                    from opportunities as o
                    join customers as c on o.customer_id = c.customer_id
                    where o.stage = '受注'
                    group by c.industry, c.customer_name
                )
                select
                    industry,
                    customer_name,
                    won_amount,
                    rank() over (
                        partition by industry
                        order by won_amount desc
                    ) as industry_rank
                from won
                order by industry, industry_rank, customer_name
            """,
        },
        {
            "id": "window_02",
            "title": "前月からの利用額増減",
            "answer": ROOT / "answers" / "window_02.sql",
            "expected": """
                select
                    customer_id,
                    usage_month,
                    usage_amount,
                    usage_amount - lag(usage_amount) over (
                        partition by customer_id
                        order by usage_month
                    ) as diff_from_previous_month
                from monthly_usage
                order by customer_id, usage_month
            """,
        },
    ],
    "dbt": [
        {
            "id": "dbt_01",
            "title": "dbtモデルの顧客別サマリを確認",
            "answer": ROOT / "answers" / "dbt_01.sql",
            "expected": """
                select
                    customer_name,
                    industry,
                    total_won_amount,
                    total_usage_amount,
                    high_priority_tickets,
                    health_label
                from customer_health_summary
                order by total_won_amount desc, customer_name
            """,
        }
    ],
}


def connect() -> duckdb.DuckDBPyConnection:
    return duckdb.connect(str(DB_PATH))


def normalize_rows(rows: list[tuple]) -> list[tuple]:
    return [tuple("" if value is None else value for value in row) for row in rows]


def run_query(conn: duckdb.DuckDBPyConnection, sql: str) -> tuple[list[str], list[tuple]]:
    result = conn.execute(sql)
    columns = [column[0] for column in result.description or []]
    return columns, normalize_rows(result.fetchall())


def validate_lesson(group: str) -> bool:
    if not DB_PATH.exists():
        click.echo("DBがまだありません。まず `uv run pval setup` を実行してください。")
        return False

    ok = True
    with connect() as conn:
        for lesson in LESSONS[group]:
            answer_path = lesson["answer"]
            click.echo(f"\n[{lesson['id']}] {lesson['title']}")
            if not answer_path.exists():
                click.echo(f"  NG: {answer_path.relative_to(ROOT)} が見つかりません")
                ok = False
                continue

            answer_sql = answer_path.read_text(encoding="utf-8").strip()
            if "TODO" in answer_sql or not answer_sql:
                click.echo("  NG: まだTODOのままです。SQLを書いてみましょう。")
                ok = False
                continue

            try:
                answer_columns, answer_rows = run_query(conn, answer_sql)
                expected_columns, expected_rows = run_query(conn, lesson["expected"])
            except Exception as exc:
                click.echo(f"  NG: SQL実行でこけました: {exc}")
                ok = False
                continue

            if answer_columns != expected_columns:
                click.echo(f"  NG: 列名が違います: expected={expected_columns}, actual={answer_columns}")
                ok = False
            elif answer_rows != expected_rows:
                click.echo("  NG: 結果が違います。惜しい、あと一歩。")
                click.echo(f"      expected first rows: {expected_rows[:3]}")
                click.echo(f"      actual first rows:   {answer_rows[:3]}")
                ok = False
            else:
                click.echo(f"  OK: {len(answer_rows)} rows。ナイス集計です。")
    return ok


@click.group()
def main() -> None:
    """DuckDB SQL quest validator."""


@main.command()
def setup() -> None:
    """Create the local DuckDB training database."""
    from pval.seed import seed_database

    seed_database(DB_PATH)
    click.echo(f"DBを作りました: {DB_PATH.relative_to(ROOT)}")


def lesson_command(group: str):
    def command() -> None:
        success = validate_lesson(group)
        if not success:
            sys.exit(1)

    return command


for lesson_group in LESSONS:
    main.command(name=lesson_group)(lesson_command(lesson_group))


@main.command(name="all")
def all_lessons() -> None:
    """Validate all lessons."""
    success = True
    for group in LESSONS:
        click.echo(f"\n=== {group.upper()} ===")
        success = validate_lesson(group) and success
    if not success:
        sys.exit(1)

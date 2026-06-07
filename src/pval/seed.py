from __future__ import annotations

from pathlib import Path

import duckdb


def seed_database(db_path: Path) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    if db_path.exists():
        db_path.unlink()

    with duckdb.connect(str(db_path)) as conn:
        conn.execute(
            """
            create table sales_reps (
                rep_id integer primary key,
                rep_name varchar,
                team varchar
            )
            """
        )
        conn.execute(
            """
            insert into sales_reps values
                (1, '青山 まこと', '首都圏エンタープライズ'),
                (2, '三田 かおり', '西日本ソリューション'),
                (3, '柏木 りょう', '公共・教育'),
                (4, '新橋 なお', '中堅法人')
            """
        )

        conn.execute(
            """
            create table customers (
                customer_id integer primary key,
                customer_name varchar,
                industry varchar,
                region varchar,
                employee_count integer,
                rep_id integer
            )
            """
        )
        conn.execute(
            """
            insert into customers values
                (101, '東都メディカル', 'ヘルスケア', '東京', 2800, 1),
                (102, '西日本ロジスティクス', '物流', '大阪', 1900, 2),
                (103, 'ミライ学園グループ', '教育', '福岡', 850, 3),
                (104, '北星リテール', '小売', '北海道', 1200, 4),
                (105, '関東スマートファクトリー', '製造', '埼玉', 3600, 1),
                (106, '瀬戸内フーズ', '小売', '広島', 650, 2),
                (107, '中央シティホールディングス', '金融', '東京', 5200, 1),
                (108, '未来市役所', '公共', '神奈川', 3100, 3)
            """
        )

        conn.execute(
            """
            create table opportunities (
                opportunity_id integer primary key,
                customer_id integer,
                rep_id integer,
                opportunity_name varchar,
                solution varchar,
                stage varchar,
                amount integer,
                close_date date
            )
            """
        )
        conn.execute(
            """
            insert into opportunities values
                (1001, 101, 1, '閉域ネットワーク更改', 'ネットワーク', '受注', 6400000, '2026-01-18'),
                (1002, 102, 2, '拠点VPN統合', 'ネットワーク', '受注', 3200000, '2026-01-25'),
                (1003, 103, 3, '校務クラウド移行', 'クラウド', '提案中', 1800000, '2026-02-08'),
                (1004, 104, 4, '店舗回線増強', 'ネットワーク', '受注', 1250000, '2026-02-12'),
                (1005, 105, 1, 'IoTデータ基盤', 'クラウド', '受注', 7800000, '2026-02-20'),
                (1006, 106, 2, 'コールセンターDX', '音声', '失注', 2200000, '2026-03-02'),
                (1007, 107, 1, 'ゼロトラスト導入', 'セキュリティ', '受注', 9100000, '2026-03-15'),
                (1008, 108, 3, '庁内ネットワーク刷新', 'ネットワーク', '提案中', 5400000, '2026-03-22'),
                (1009, 102, 2, '物流可視化ダッシュボード', 'データ活用', '受注', 2600000, '2026-04-10'),
                (1010, 103, 3, 'オンライン授業配信強化', 'クラウド', '受注', 2100000, '2026-04-18'),
                (1011, 104, 4, '店舗セキュリティ強化', 'セキュリティ', '提案中', 900000, '2026-05-05'),
                (1012, 106, 2, '受発注EDI刷新', 'データ活用', '受注', 4100000, '2026-05-20')
            """
        )

        conn.execute(
            """
            create table monthly_usage (
                customer_id integer,
                usage_month date,
                active_ids integer,
                usage_amount integer
            )
            """
        )
        conn.execute(
            """
            insert into monthly_usage values
                (101, '2026-01-01', 420, 880000), (101, '2026-02-01', 455, 930000), (101, '2026-03-01', 470, 970000),
                (102, '2026-01-01', 300, 620000), (102, '2026-02-01', 340, 700000), (102, '2026-03-01', 390, 820000),
                (103, '2026-01-01', 180, 350000), (103, '2026-02-01', 210, 390000), (103, '2026-03-01', 260, 470000),
                (104, '2026-01-01', 150, 310000), (104, '2026-02-01', 148, 300000), (104, '2026-03-01', 170, 345000),
                (105, '2026-01-01', 510, 1200000), (105, '2026-02-01', 560, 1330000), (105, '2026-03-01', 610, 1460000),
                (106, '2026-01-01', 130, 260000), (106, '2026-02-01', 155, 315000), (106, '2026-03-01', 190, 405000),
                (107, '2026-01-01', 720, 1620000), (107, '2026-02-01', 760, 1710000), (107, '2026-03-01', 805, 1840000),
                (108, '2026-01-01', 410, 790000), (108, '2026-02-01', 430, 810000), (108, '2026-03-01', 450, 850000)
            """
        )

        conn.execute(
            """
            create table support_tickets (
                ticket_id integer primary key,
                customer_id integer,
                opened_at date,
                category varchar,
                priority varchar,
                status varchar
            )
            """
        )
        conn.execute(
            """
            insert into support_tickets values
                (501, 101, '2026-02-03', '請求', '中', '解決'),
                (502, 102, '2026-02-11', '回線品質', '高', '解決'),
                (503, 102, '2026-03-09', 'API', '高', '対応中'),
                (504, 103, '2026-03-13', '設定', '低', '解決'),
                (505, 104, '2026-03-18', '障害', '緊急', '解決'),
                (506, 105, '2026-03-22', '認証', '中', '対応中'),
                (507, 107, '2026-04-01', 'セキュリティ', '高', '解決'),
                (508, 107, '2026-04-06', 'セキュリティ', '緊急', '対応中'),
                (509, 108, '2026-04-10', '回線品質', '中', '解決')
            """
        )

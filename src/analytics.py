from database import get_connection, DB_NAME


def get_sales_summary(db_name: str = DB_NAME) -> dict:
    with get_connection(db_name) as conn:
        row = dict(conn.execute("""
            SELECT COUNT(*) AS receipts_count,
                   COALESCE(SUM(total_amount), 0.0) AS revenue,
                   COALESCE(SUM(profit), 0.0) AS total_profit
            FROM sales
        """).fetchone())
        row["avg_check"] = round(row["revenue"] / row["receipts_count"], 2) if row["receipts_count"] else 0.0
        return row


def abc_analysis(db_name: str = DB_NAME) -> list:
    with get_connection(db_name) as conn:
        rows = conn.execute("""
            SELECT p.name, p.category, COALESCE(SUM(s.total_amount), 0.0) AS revenue
            FROM products p LEFT JOIN sales s ON p.id = s.product_id
            GROUP BY p.id ORDER BY revenue DESC
        """).fetchall()
    total_rev = sum(r["revenue"] for r in rows)
    res, cum = [], 0.0
    for r in rows:
        share = (r["revenue"] / total_rev * 100) if total_rev > 0 else 0.0
        cum += share
        grp = "C" if total_rev == 0 or r["revenue"] == 0 else ("A" if cum <= 80 else ("B" if cum <= 95 else "C"))
        res.append({
            "name": r["name"],
            "revenue": round(r["revenue"], 2),
            "share_percent": round(share, 1),
            "abc_group": grp
        })
    return res
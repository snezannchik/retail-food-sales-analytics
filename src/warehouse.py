from datetime import date, timedelta
from database import get_connection, DB_NAME


def list_products(db_name: str = DB_NAME) -> list:
    with get_connection(db_name) as conn:
        rows = conn.execute("SELECT * FROM products ORDER BY id").fetchall()
        return [dict(r) for r in rows]


def receive_goods(product_id: int, qty: int, db_name: str = DB_NAME) -> bool:
    if qty <= 0:
        raise ValueError("Количество принимаемого товара должно быть больше нуля.")
    with get_connection(db_name) as conn:
        cur = conn.execute("UPDATE products SET stock_qty = stock_qty + ? WHERE id = ?", (qty, product_id))
        conn.commit()
        return cur.rowcount > 0


def get_expiring_soon(days: int = 5, db_name: str = DB_NAME) -> list:
    limit_date = str(date.today() + timedelta(days=days))
    with get_connection(db_name) as conn:
        rows = conn.execute(
            "SELECT * FROM products WHERE expiry_date <= ? AND stock_qty > 0 ORDER BY expiry_date",
            (limit_date,)
        ).fetchall()
        return [dict(r) for r in rows]
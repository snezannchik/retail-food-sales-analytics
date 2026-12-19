from datetime import datetime
from database import get_connection, DB_NAME


def register_sale(product_id: int, quantity: int, db_name: str = DB_NAME) -> dict:
    if quantity <= 0:
        raise ValueError("Количество товара в чеке должно быть больше нуля.")
    with get_connection(db_name) as conn:
        product = conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
        if not product:
            raise ValueError(f"Товар с ID={product_id} не найден.")
        if product["stock_qty"] < quantity:
            raise ValueError(f"Недостаточно товара на складе (доступно: {product['stock_qty']}).")

        total_amount = round(product["retail_price"] * quantity, 2)
        profit = round((product["retail_price"] - product["purchase_price"]) * quantity, 2)
        sale_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn.execute("UPDATE products SET stock_qty = stock_qty - ? WHERE id = ?", (quantity, product_id))
        conn.execute(
            "INSERT INTO sales (product_id, quantity, total_amount, profit, sale_date) VALUES (?, ?, ?, ?, ?)",
            (product_id, quantity, total_amount, profit, sale_date)
        )
        conn.commit()
        return {
            "product_name": product["name"],
            "quantity": quantity,
            "total_amount": total_amount,
            "profit": profit
        }
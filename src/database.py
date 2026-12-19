import sqlite3
from datetime import date, timedelta

DB_NAME = "retail_store.db"


def get_connection(db_name: str = DB_NAME) -> sqlite3.Connection:
    conn = sqlite3.connect(db_name)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_name: str = DB_NAME) -> None:
    with get_connection(db_name) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                purchase_price REAL NOT NULL,
                retail_price REAL NOT NULL,
                stock_qty INTEGER NOT NULL DEFAULT 0,
                expiry_date TEXT NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                total_amount REAL NOT NULL,
                profit REAL NOT NULL,
                sale_date TEXT NOT NULL,
                FOREIGN KEY (product_id) REFERENCES products(id)
            )
        """)
        conn.commit()


def seed_demo_data(db_name: str = DB_NAME) -> None:
    init_db(db_name)
    with get_connection(db_name) as conn:
        if conn.execute("SELECT COUNT(*) FROM products").fetchone()[0] > 0:
            return
        today = date.today()
        demo_products = [
            ("Молоко 3.2% 1л", "Молочная продукция", 62.0, 89.0, 45, str(today + timedelta(days=3))),
            ("Хлеб Бородинский", "Хлебобулочные изделия", 30.0, 48.0, 30, str(today + timedelta(days=2))),
            ("Сыр Российский 1кг", "Молочная продукция", 520.0, 740.0, 15, str(today + timedelta(days=20))),
            ("Яблоки Голден 1кг", "Овощи и фрукты", 95.0, 145.0, 50, str(today + timedelta(days=10))),
            ("Кофе зерновой 250г", "Бакалея", 310.0, 490.0, 20, str(today + timedelta(days=180))),
        ]
        cursor = conn.cursor()
        cursor.executemany(
            "INSERT INTO products (name, category, purchase_price, retail_price, stock_qty, expiry_date) VALUES (?, ?, ?, ?, ?, ?)",
            demo_products
        )
        conn.commit()
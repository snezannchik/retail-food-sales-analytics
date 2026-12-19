import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from database import seed_demo_data
from pos_sales import register_sale
from warehouse import list_products

class TestRetailSales(unittest.TestCase):
    def test_sale_reduces_stock(self):
        db = "test_tmp.db"
        seed_demo_data(db)
        before = list_products(db)[0]["stock_qty"]
        register_sale(1, 2, db)
        self.assertEqual(before - 2, list_products(db)[0]["stock_qty"])
        try:
            os.remove(db)
        except PermissionError:
            pass

if __name__ == "__main__":
    unittest.main()
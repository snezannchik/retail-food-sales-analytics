from database import seed_demo_data
from warehouse import list_products, receive_goods, get_expiring_soon
from pos_sales import register_sale
from analytics import get_sales_summary, abc_analysis


def main():
    seed_demo_data()
    while True:
        print("\n=== RetailFoodAnalytics: Учет и анализ продаж ===")
        print("1. Товары и остатки | 2. Продажа | 3. Приход | 4. Сроки годности | 5. ABC-анализ | 0. Выход")
        ch = input("Выбор: ").strip()
        if ch == "1":
            for p in list_products():
                print(p)
        elif ch == "2":
            print(register_sale(int(input("ID товара: ")), int(input("Количество: "))))
        elif ch == "3":
            receive_goods(int(input("ID товара: ")), int(input("Количество прихода: ")))
        elif ch == "4":
            for item in get_expiring_soon():
                print(item)
        elif ch == "5":
            print("Сводка:", get_sales_summary())
            print("ABC-анализ:", abc_analysis())
        elif ch == "0":
            break


if __name__ == "__main__":
    main()
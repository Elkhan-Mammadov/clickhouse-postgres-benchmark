import csv
import random

random.seed(42)

NUM_ORDERS = 10_000_000

payment_methods = [
    "Cash",
    "Card",
    "Online"
]

with open("data/fact_orders.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow([
        "order_id",
        "customer_id",
        "menu_item_id",
        "restaurant_id",
        "date_id",
        "quantity",
        "unit_price",
        "total_amount",
        "discount",
        "payment_method"
    ])

    for order_id in range(1, NUM_ORDERS + 1):

        customer_id = random.randint(1, 100000)
        menu_item_id = random.randint(1, 42)
        restaurant_id = random.randint(1, 100)
        date_id = random.randint(1, 2192)

        quantity = random.randint(1, 5)
        unit_price = round(random.uniform(2, 30), 2)

        discount = random.choice([0, 5, 10, 15, 20])

        total_amount = round(
            quantity * unit_price * (100 - discount) / 100,
            2
        )

        payment_method = random.choice(payment_methods)

        writer.writerow([
            order_id,
            customer_id,
            menu_item_id,
            restaurant_id,
            date_id,
            quantity,
            unit_price,
            total_amount,
            discount,
            payment_method
        ])

print("fact_orders.csv created successfully.")

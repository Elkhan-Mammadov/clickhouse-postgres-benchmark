import csv

with open("data/lookup/menu_items.csv", "r", encoding="utf-8") as infile, \
     open("data/dim_menu_item.csv", "w", newline="", encoding="utf-8") as outfile:

    reader = csv.DictReader(infile)
    writer = csv.writer(outfile)

    writer.writerow([
        "menu_item_id",
        "item_name",
        "category",
        "calories",
        "preparation_time",
        "is_vegetarian",
        "price"
    ])

    menu_item_id = 1

    for row in reader:
        writer.writerow([
            menu_item_id,
            row["item_name"],
            row["category"],
            row["calories"],
            row["preparation_time"],
            row["is_vegetarian"],
            row["price"]
        ])
        menu_item_id += 1

print("dim_menu_item.csv created successfully.")

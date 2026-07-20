import csv
import random

NUM_RESTAURANTS = 100


def read_list(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


restaurant_names = read_list("data/lookup/restaurant_names.txt")
cities = read_list("data/lookup/cities.txt")

cuisine_types = [
    "Azerbaijani",
    "Turkish",
    "Italian",
    "Fast Food",
    "European",
    "Asian"
]

with open("data/dim_restaurant.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow([
        "restaurant_id",
        "restaurant_name",
        "city",
        "cuisine_type",
        "opening_year",
        "rating"
    ])

    for restaurant_id in range(1, NUM_RESTAURANTS + 1):

        restaurant_name = random.choice(restaurant_names) + f" {restaurant_id}"
        city = random.choice(cities)
        cuisine = random.choice(cuisine_types)
        opening_year = random.randint(1995, 2025)
        rating = round(random.uniform(3.5, 5.0), 1)

        writer.writerow([
            restaurant_id,
            restaurant_name,
            city,
            cuisine,
            opening_year,
            rating
        ])

print("dim_restaurant.csv created successfully.")

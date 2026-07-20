import csv
import random

NUM_CUSTOMERS = 100000


def read_list(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


male_names = read_list("data/lookup/male_first_names.txt")
female_names = read_list("data/lookup/female_first_names.txt")
cities = read_list("data/lookup/cities.txt")

last_names = []
with open("data/lookup/last_names.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        last_names.append(row)

with open("data/dim_customer.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow([
        "customer_id",
        "first_name",
        "last_name",
        "gender",
        "city",
        "birth_year"
    ])

    for customer_id in range(1, NUM_CUSTOMERS + 1):

        gender = random.choice(["Male", "Female"])

        if gender == "Male":
            first_name = random.choice(male_names)
            last_name = random.choice(last_names)["male"]
        else:
            first_name = random.choice(female_names)
            last_name = random.choice(last_names)["female"]

        city = random.choice(cities)
        birth_year = random.randint(1960, 2007)

        writer.writerow([
            customer_id,
            first_name,
            last_name,
            gender,
            city,
            birth_year
        ])

print("dim_customer.csv created successfully.")

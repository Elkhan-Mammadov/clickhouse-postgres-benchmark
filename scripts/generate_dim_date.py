import csv
from datetime import date, timedelta

start_date = date(2020, 1, 1)
end_date = date(2025, 12, 31)

with open("data/dim_date.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow([
        "date_id",
        "full_date",
        "day",
        "month",
        "quarter",
        "year"
    ])

    current = start_date
    date_id = 1

    while current <= end_date:
        writer.writerow([
            date_id,
            current.isoformat(),
            current.day,
            current.month,
            (current.month - 1) // 3 + 1,
            current.year
        ])

        current += timedelta(days=1)
        date_id += 1

print("dim_date.csv created successfully.")

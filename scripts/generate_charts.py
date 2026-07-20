import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/results.csv")

# -------------------------
# Latency Chart
# -------------------------

plt.figure(figsize=(10,6))

x = range(len(df))

plt.bar(
    [i-0.2 for i in x],
    df["PG Median"],
    width=0.4,
    label="PostgreSQL"
)

plt.bar(
    [i+0.2 for i in x],
    df["CH Median"],
    width=0.4,
    label="ClickHouse"
)

plt.xticks(x, df["Query"], rotation=30)

plt.ylabel("Seconds")
plt.title("Median Query Latency")
plt.legend()

plt.tight_layout()

plt.savefig("reports/latency_chart.png")

plt.close()

# -------------------------
# Speedup Chart
# -------------------------

plt.figure(figsize=(10,6))

plt.bar(df["Query"], df["Speedup"])

plt.xticks(rotation=30)

plt.ylabel("Speedup (x)")
plt.title("ClickHouse Speedup over PostgreSQL")

plt.tight_layout()

plt.savefig("reports/speedup_chart.png")

print("Charts generated successfully.")

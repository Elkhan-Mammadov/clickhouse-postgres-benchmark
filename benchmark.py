import subprocess
import time
import csv
import statistics
from pathlib import Path

POSTGRES_CONTAINER = "benchmark-postgres"
CLICKHOUSE_CONTAINER = "benchmark-clickhouse"

PG_DATABASE = "restaurant_dw"
CH_DATABASE = "restaurant_dw"

pg_queries = sorted(Path("benchmark/postgres").glob("*.sql"))
ch_queries = sorted(Path("benchmark/clickhouse").glob("*.sql"))

results = []


def run_postgres(sql_file):
    sql = sql_file.read_text()

    cmd = [
        "docker", "exec", "-i",
        POSTGRES_CONTAINER,
        "psql",
        "-U", "postgres",
        "-d", PG_DATABASE,
        "-t",
        "-c", sql
    ]

    start = time.perf_counter()
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    end = time.perf_counter()

    return end - start


def run_clickhouse(sql_file):
    sql = sql_file.read_text()

    cmd = [
        "docker", "exec", "-i",
        CLICKHOUSE_CONTAINER,
        "clickhouse-client",
        "--database", CH_DATABASE,
        "--query", sql
    ]

    start = time.perf_counter()
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    end = time.perf_counter()

    return end - start


print("=" * 60)
print("ClickHouse vs PostgreSQL Benchmark")
print("=" * 60)

for pg_file, ch_file in zip(pg_queries, ch_queries):

    print(f"\nRunning {pg_file.name}")

    # Warm-up
    run_postgres(pg_file)
    run_clickhouse(ch_file)

    pg_times = []
    ch_times = []

    for i in range(5):
        print(f"  Iteration {i+1}/5")

        pg_times.append(run_postgres(pg_file))
        ch_times.append(run_clickhouse(ch_file))

    pg_min = min(pg_times)
    pg_med = statistics.median(pg_times)
    pg_max = max(pg_times)

    ch_min = min(ch_times)
    ch_med = statistics.median(ch_times)
    ch_max = max(ch_times)

    speedup = pg_med / ch_med if ch_med > 0 else 0

    results.append([
        pg_file.name,
        round(pg_min, 4),
        round(pg_med, 4),
        round(pg_max, 4),
        round(ch_min, 4),
        round(ch_med, 4),
        round(ch_max, 4),
        round(speedup, 2)
    ])

Path("results").mkdir(exist_ok=True)

csv_path = "results/results.csv"

with open(csv_path, "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "Query",
        "PG Min",
        "PG Median",
        "PG Max",
        "CH Min",
        "CH Median",
        "CH Max",
        "Speedup"
    ])

    writer.writerows(results)

report_path = "reports/benchmark_report.md"

Path("reports").mkdir(exist_ok=True)

with open(report_path, "w") as f:

    f.write("# Benchmark Report\n\n")

    f.write("| Query | PG Median | CH Median | Speedup |\n")
    f.write("|------|----------:|----------:|---------:|\n")

    for r in results:
        f.write(
            f"| {r[0]} | {r[2]} | {r[5]} | {r[7]}x |\n"
        )

print("\n")
print("=" * 60)
print("Benchmark Completed")
print("=" * 60)

for r in results:
    print(f"{r[0]:30} {r[7]}x")

print("\nCSV :", csv_path)
print("Report :", report_path)

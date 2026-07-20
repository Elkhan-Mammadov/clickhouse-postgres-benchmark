# ClickHouse vs PostgreSQL Benchmark

## Overview

This project benchmarks ClickHouse and PostgreSQL using the same analytical workload on a Restaurant Data Warehouse dataset containing 10 million rows.

The goal is to compare query execution performance for OLAP workloads.

---

## Technologies

- PostgreSQL
- ClickHouse
- Docker
- Python
- Pandas
- Matplotlib

---

## Dataset

- Restaurant Data Warehouse
- Fact table: 10,000,000 rows
- Multiple dimension tables
- Star schema

---

## Benchmark Methodology

- Same dataset in both databases
- Same SQL queries
- Warm-up execution
- Five benchmark iterations
- Median execution time
- Speedup calculation

---

## Benchmark Queries

1. Count
2. Sales Summary
3. Restaurant Ranking
4. City Performance
5. Menu Analysis
6. Payment Dashboard
7. Monthly Sales
8. Customer Segmentation

---

## Results

ClickHouse significantly outperformed PostgreSQL for analytical workloads.

Maximum observed speedup:

- **10.69× faster**

---

## Generated Reports

The benchmark generates:

- `results/results.csv`
- `reports/benchmark_report.md`
- `reports/latency_chart.png`
- `reports/speedup_chart.png`

---

## Run

Start containers:

```bash
make up
```

Load data:

```bash
make load
```

Run benchmark:

```bash
python benchmark.py
```

Generate charts:

```bash
python scripts/generate_charts.py
```

---

## Conclusion

ClickHouse provides substantially better performance than PostgreSQL for analytical workloads while PostgreSQL remains an excellent choice for transactional systems.

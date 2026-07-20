SELECT
    d.year,
    SUM(f.total_amount) AS total_sales,
    AVG(f.total_amount) AS average_order,
    COUNT(*) AS total_orders
FROM fact_orders f
JOIN dim_date d
ON f.date_id = d.date_id
WHERE d.year = 2024
GROUP BY d.year;

SELECT
    r.city,
    SUM(f.total_amount) AS revenue,
    COUNT(*) AS total_orders
FROM fact_orders f
JOIN dim_restaurant r
ON f.restaurant_id = r.restaurant_id
JOIN dim_date d
ON f.date_id = d.date_id
WHERE d.year = 2024
GROUP BY
    r.city
ORDER BY revenue DESC;

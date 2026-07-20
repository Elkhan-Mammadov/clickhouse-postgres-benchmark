SELECT
    r.restaurant_name,
    SUM(f.total_amount) AS revenue
FROM fact_orders f
JOIN dim_restaurant r
ON f.restaurant_id = r.restaurant_id
GROUP BY
    r.restaurant_name
ORDER BY
    revenue DESC
LIMIT 10;

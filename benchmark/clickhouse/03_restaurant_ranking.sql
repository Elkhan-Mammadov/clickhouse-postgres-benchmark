SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    SUM(f.total_amount) AS total_spent
FROM fact_orders f
JOIN dim_customer c
ON f.customer_id = c.customer_id
GROUP BY
    c.customer_id,
    c.first_name,
    c.last_name
ORDER BY total_spent DESC;

SELECT
    d.year,
    r.city,
    c.gender,
    m.category,
    SUM(f.total_amount) AS revenue
FROM fact_orders f
JOIN dim_customer c
    ON f.customer_id = c.customer_id
JOIN dim_restaurant r
    ON f.restaurant_id = r.restaurant_id
JOIN dim_menu_item m
    ON f.menu_item_id = m.menu_item_id
JOIN dim_date d
    ON f.date_id = d.date_id
GROUP BY
    d.year,
    r.city,
    c.gender,
    m.category
ORDER BY revenue DESC
LIMIT 20;

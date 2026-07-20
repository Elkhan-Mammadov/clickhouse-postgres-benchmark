SELECT
    d.year,
    d.month,
    SUM(f.total_amount) AS revenue,
    RANK() OVER (
        ORDER BY SUM(f.total_amount) DESC
    ) AS revenue_rank
FROM fact_orders f
JOIN dim_date d
ON f.date_id = d.date_id
GROUP BY
    d.year,
    d.month
ORDER BY
    d.year,
    d.month;

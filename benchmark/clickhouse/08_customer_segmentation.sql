SELECT
    order_id,
    customer_id,
    restaurant_id,
    menu_item_id,
    total_amount,
    payment_method
FROM fact_orders
WHERE order_id = 500000;

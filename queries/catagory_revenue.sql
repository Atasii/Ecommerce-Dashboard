SELECT
    prod.product_category_name AS category,
    ROUND(SUM(i.price), 2) AS revenue,
    COUNT(*) AS units_sold
FROM items i
JOIN products prod ON i.product_id = prod.product_id
GROUP BY category
ORDER BY revenue DESC
LIMIT 10;
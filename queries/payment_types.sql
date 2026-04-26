SELECT
    payment_type,
    COUNT(*) AS num_transactions,
    ROUND(SUM(payment_value), 2) AS total_value
FROM payments
GROUP BY payment_type
ORDER BY total_value DESC;
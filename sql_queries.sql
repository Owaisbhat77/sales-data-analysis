-- Same analysis as analysis.py, but in SQL. Table: sales (order_id, order_date, city, category, product,
-- quantity, unit_price, discount_pct, payment_mode, customer_age)
-- I wrote these while learning SQL, they helped me understand GROUP BY properly.

-- 1. Total revenue
SELECT SUM(quantity * unit_price * (1 - discount_pct/100.0)) AS total_revenue FROM sales;

-- 2. Revenue by category
SELECT category, ROUND(SUM(quantity * unit_price * (1 - discount_pct/100.0)),2) AS revenue
FROM sales GROUP BY category ORDER BY revenue DESC;

-- 3. Top 5 products by revenue
SELECT product, ROUND(SUM(quantity * unit_price * (1 - discount_pct/100.0)),2) AS revenue
FROM sales GROUP BY product ORDER BY revenue DESC LIMIT 5;

-- 4. Monthly revenue trend
SELECT strftime('%Y-%m', order_date) AS month,
       ROUND(SUM(quantity * unit_price * (1 - discount_pct/100.0)),2) AS revenue
FROM sales GROUP BY month ORDER BY month;

-- 5. Revenue by city
SELECT city, ROUND(SUM(quantity * unit_price * (1 - discount_pct/100.0)),2) AS revenue
FROM sales GROUP BY city ORDER BY revenue DESC;

-- 6. WHERE vs HAVING example (this confused me for a long time):
-- WHERE filters rows before grouping, HAVING filters groups after grouping.
-- Cities whose total revenue is more than 500000:
SELECT city, SUM(quantity * unit_price * (1 - discount_pct/100.0)) AS revenue
FROM sales WHERE category != 'Groceries'
GROUP BY city HAVING revenue > 500000 ORDER BY revenue DESC;

-- 7. Payment mode share
SELECT payment_mode, COUNT(*) AS orders FROM sales GROUP BY payment_mode ORDER BY orders DESC;

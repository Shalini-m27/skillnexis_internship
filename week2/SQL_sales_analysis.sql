CREATE DATABASE sales_analysis;
USE sales_analysis;
SELECT * FROM sales;
SELECT customer_name, total_price
FROM sales;
SELECT *
FROM sales
WHERE region = 'South';
SELECT *
FROM sales
ORDER BY total_price DESC;
SELECT category, SUM(total_price)
FROM sales
GROUP BY category;
SELECT
    SUM(total_price) AS total_revenue,
    AVG(total_price) AS average_order_value,
    COUNT(*) AS total_orders
FROM sales;
SELECT SUM(total_price) AS total_revenue
FROM sales;
SELECT AVG(total_price) AS average_order_value
FROM sales;
SELECT COUNT(*) AS total_orders
FROM sales;
SELECT
    MIN(total_price) AS minimum_price,
    MAX(total_price) AS maximum_price
FROM sales;
SELECT
    category,
    SUM(total_price) AS category_revenue
FROM sales
GROUP BY category;
SELECT
    region,
    SUM(total_price) AS regional_revenue
FROM sales
GROUP BY region;
SELECT
    category,
    AVG(total_price) AS average_order_value
FROM sales
GROUP BY category;
SELECT
    customer_name,
    COUNT(*) AS order_count
FROM sales
GROUP BY customer_name
HAVING COUNT(*) > 1;
SELECT
    customer_name,
    COUNT(*) AS order_count
FROM sales
GROUP BY customer_name
ORDER BY order_count DESC;
SELECT
    customer_name,
    SUM(total_price) AS total_revenue
FROM sales
GROUP BY customer_name
ORDER BY total_revenue DESC
LIMIT 5;
SELECT
    ROUND(AVG(total_price), 2) AS average_order_value
FROM sales;
SELECT
    region,
    ROUND(AVG(total_price), 2) AS average_order_value
FROM sales
GROUP BY region;
CREATE TEMPORARY TABLE customer_lookup AS
SELECT DISTINCT customer_name
FROM sales;

-- INNER JOIN
SELECT
    s.order_id,
    s.customer_name,
    s.total_price,
    c.customer_name AS matched_customer
FROM sales s
INNER JOIN customer_lookup c
ON s.customer_name = c.customer_name;

-- LEFT JOIN
SELECT
    c.customer_name,
    s.order_id,
    s.total_price
FROM customer_lookup c
LEFT JOIN sales s
ON c.customer_name = s.customer_name;
CREATE TEMPORARY TABLE customer_lookup AS
SELECT DISTINCT customer_name
FROM sales;
SELECT
    c.customer_name,
    s.order_id,
    s.total_price
FROM customer_lookup c
LEFT JOIN sales s
ON c.customer_name = s.customer_name;
DESCRIBE sales;
ALTER TABLE sales
CHANGE COLUMN `ï»¿order_id` order_id INT;
DESCRIBE sales;
SELECT
    c.customer_name,
    s.order_id,
    s.total_price
FROM customer_lookup c
LEFT JOIN sales s
ON c.customer_name = s.customer_name;
SELECT
    order_id,
    customer_name,
    total_price
FROM sales
WHERE total_price > (
    SELECT AVG(total_price)
    FROM sales
);

-- Find customers whose revenue is above
-- average revenue per customer
SELECT
    customer_name,
    SUM(total_price) AS customer_revenue
FROM sales
GROUP BY customer_name
HAVING SUM(total_price) > (
    SELECT AVG(customer_revenue)
    FROM (
        SELECT SUM(total_price) AS customer_revenue
        FROM sales
        GROUP BY customer_name
    ) AS customer_totals
);
SELECT
    order_id,
    quantity,
    CASE
        WHEN quantity >= 8 THEN 'High Quantity'
        WHEN quantity >= 4 THEN 'Medium Quantity'
        ELSE 'Low Quantity'
    END AS quantity_category
FROM sales;

-- Classify orders by total price
SELECT
    order_id,
    total_price,
    CASE
        WHEN total_price >= 20000 THEN 'High Value'
        WHEN total_price >= 10000 THEN 'Medium Value'
        ELSE 'Low Value'
    END AS order_category
FROM sales;
SELECT
    COUNT(*) AS total_orders,
    COUNT(DISTINCT customer_name) AS total_customers,
    SUM(total_price) AS total_revenue,
    ROUND(AVG(total_price), 2) AS average_order_value
FROM sales;







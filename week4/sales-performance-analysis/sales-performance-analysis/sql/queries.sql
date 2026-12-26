-- SQLite queries on table `sales` (loaded from data/processed/sales_clean.csv)

-- name: kpi_summary
SELECT ROUND(SUM(sales),2) AS total_sales, ROUND(SUM(profit),2) AS total_profit,
       ROUND(100.0*SUM(profit)/SUM(sales),2) AS margin_pct,
       SUM(units_sold) AS units_sold, ROUND(SUM(discounts),2) AS total_discounts
FROM sales;

-- name: by_segment
SELECT segment, ROUND(SUM(sales),2) AS sales, ROUND(SUM(profit),2) AS profit,
       ROUND(100.0*SUM(profit)/SUM(sales),2) AS margin_pct
FROM sales GROUP BY segment ORDER BY profit DESC;

-- name: by_country
SELECT country, ROUND(SUM(sales),2) AS sales, ROUND(SUM(profit),2) AS profit,
       ROUND(100.0*SUM(profit)/SUM(sales),2) AS margin_pct
FROM sales GROUP BY country ORDER BY sales DESC;

-- name: by_product
SELECT product, SUM(units_sold) AS units_sold, ROUND(SUM(sales),2) AS sales,
       ROUND(SUM(profit),2) AS profit, ROUND(100.0*SUM(profit)/SUM(sales),2) AS margin_pct
FROM sales GROUP BY product ORDER BY profit DESC;

-- name: by_discount_band
SELECT discount_band, ROUND(SUM(sales),2) AS sales, ROUND(SUM(profit),2) AS profit,
       ROUND(100.0*SUM(profit)/SUM(sales),2) AS margin_pct
FROM sales GROUP BY discount_band ORDER BY margin_pct DESC;

-- name: segment_discount
SELECT segment, discount_band, ROUND(SUM(sales),2) AS sales, ROUND(SUM(profit),2) AS profit,
       ROUND(100.0*SUM(profit)/SUM(sales),2) AS margin_pct
FROM sales GROUP BY segment, discount_band ORDER BY segment, margin_pct DESC;

-- name: monthly_trend
SELECT strftime('%Y-%m', date) AS month, ROUND(SUM(sales),2) AS sales, ROUND(SUM(profit),2) AS profit
FROM sales GROUP BY month ORDER BY month;

-- name: like_for_like_sep_dec
SELECT year, ROUND(SUM(sales),2) AS sales, ROUND(SUM(profit),2) AS profit, SUM(units_sold) AS units_sold
FROM sales WHERE month_number >= 9 GROUP BY year ORDER BY year;

-- name: loss_rows
SELECT segment, discount_band, COUNT(*) AS loss_rows, ROUND(SUM(profit),2) AS total_loss
FROM sales WHERE profit < 0 GROUP BY segment, discount_band ORDER BY total_loss;

-- name: top_country_per_product
WITH t AS (
  SELECT product, country, SUM(profit) AS profit,
         RANK() OVER (PARTITION BY product ORDER BY SUM(profit) DESC) AS rnk
  FROM sales GROUP BY product, country)
SELECT product, country, ROUND(profit,2) AS profit FROM t WHERE rnk = 1 ORDER BY profit DESC;

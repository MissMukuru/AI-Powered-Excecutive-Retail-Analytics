CREATE VIEW product_profitability AS
SELECT product_id, product_name, category,
SUM(quantity_sold) AS total_unit_sold,
SUM(revenue) AS total_revenue,
SUM(profit) AS total_profit,
ROUND(
SUM(profit)/NULLIF(SUM(revenue), 0),
2
)AS profit_margin
FROM retail_sales
GROUP BY product_id, product_name, category;

SELECT *
FROM product_profitability
ORDER BY total_profit DESC
LIMIT 10;

CREATE VIEW executive_summary AS
SELECT
    COUNT(DISTINCT branch_id) AS total_branches,
    COUNT(DISTINCT product_id) AS total_products,
    SUM(revenue) AS total_revenue,
    SUM(profit) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(revenue), 0),
        2
    ) AS overall_profit_margin
FROM retail_sales;


SELECT * FROM executive_summary;

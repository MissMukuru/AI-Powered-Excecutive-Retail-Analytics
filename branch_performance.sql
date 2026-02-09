 CREATE VIEW branch_performance AS
SELECT
    branch_id,
    branch_name,
    location,
    SUM(revenue) AS total_revenue,
    SUM(profit) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(revenue), 0),
        2
    ) AS profit_margin
FROM retail_sales
GROUP BY branch_id, branch_name, region;

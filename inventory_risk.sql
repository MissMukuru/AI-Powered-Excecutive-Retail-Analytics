
CREATE VIEW inventory_risk AS
WITH daily_sales AS (
    SELECT
        product_id,
        branch_id,
        AVG(quantity_sold) AS avg_daily_sales
    FROM retail_sales
    GROUP BY product_id, branch_id
)
SELECT
    r.branch_id,
    r.branch_name,
    r.product_id,
    r.product_name,
    MAX(r.stock_on_hand) AS stock_on_hand,
    d.avg_daily_sales,
    ROUND(
        MAX(r.stock_on_hand) / NULLIF(d.avg_daily_sales, 0),
        1
    ) AS days_remaining,
    CASE
        WHEN MAX(r.stock_on_hand) / NULLIF(d.avg_daily_sales, 0) < 7 THEN 'Critical'
        WHEN MAX(r.stock_on_hand) / NULLIF(d.avg_daily_sales, 0) < 14 THEN 'Warning'
        ELSE 'Healthy'
    END AS stock_status
FROM retail_sales r
JOIN daily_sales d
  ON r.product_id = d.product_id
 AND r.branch_id = d.branch_id
GROUP BY
    r.branch_id,
    r.branch_name,
    r.product_id,
    r.product_name,
    d.avg_daily_sales;

SELECT *
FROM inventory_risk
ORDER BY days_remaining ASC;

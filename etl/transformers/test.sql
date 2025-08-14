-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT 
    sales_channel, 
    sale_platform, 
    shop_name, 
    purchase_date_pst, 
    order_id, 
    status, 
    platform_status, 
    msku
FROM {{ df_1 }} 
WHERE toDate(purchase_date_pst) < "2024-12-01"
LIMIT 100;
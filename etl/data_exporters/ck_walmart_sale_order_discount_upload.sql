-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
platform_order_id,
customer_order_id,
line_no,
sku,
quantity,
item_cost,
discount,
shipping_cost
from {{ df_1 }}
-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
po_id platform_order_id,
order_id customer_order_id,
line_no,
sku, 
quantity,
item_cost,
discount,
shipping_cost
from e_sale_order_upload_walmart
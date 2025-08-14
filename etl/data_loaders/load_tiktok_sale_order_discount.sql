-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
order_id,
msku,
sku, 
sku_platform_discount+sku_seller_discount discount,
shipping_fee_after_discount shipping_cost
from e_sale_order_upload_tiktok
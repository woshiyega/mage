-- Docs: https://docs.mage.ai/guides/sql-blocks
select
order_id,
sku,
msku,
quantity,
cast(msku_sale as Decimal64(4)) msku_sale
from {{ df_1 }}
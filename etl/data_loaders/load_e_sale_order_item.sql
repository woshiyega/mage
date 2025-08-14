-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT 
fid,
seller_sku,
asin,
product,
currency_code,
item_price,
quantity_ordered,
promotion_discount,
item_tax,
shipping_price,
shipping_tax,
promotion_id,
update_time from e_rsjc.e_sale_order_item final 
where fid in (select id from {{ df_1 }})
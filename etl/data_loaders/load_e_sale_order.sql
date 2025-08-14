-- Docs: https://docs.mage.ai/guides/sql-blocks
--select * from e_rsjc.e_sale_order eso where eso.
SELECT 
id, 
order_id, 
sales_channel,
purchase_date,
returns_date,
refund,
returns,
payment_method,
order_status,
buyer_name,
buyer_email,
update_date from e_rsjc.e_sale_order final 
where order_id in {{ df_1 }}
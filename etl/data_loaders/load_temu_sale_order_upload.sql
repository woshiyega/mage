-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
esou.order_id order_id,
esou.sku sku,
esou.msku msku,
esou.quantity quantity,
epsp.price * esou.quantity msku_sale
from rs_dw.e_sale_order_upload esou 
left join rs_dw.e_product_supply_price epsp 
on esou.sku =epsp.sku 
where esou.sale_channel ='TEMU';
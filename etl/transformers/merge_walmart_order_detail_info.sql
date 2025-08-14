-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
concat('fo-', ood.id) id,
ood.source_channel sales_channel,
ood.shop_name shop_name, 
ood.shop_id shop_id,
oo.order_date_cst purchase_date,
oo.order_date purchase_date_market,
oo.purchase_order_id order_id,
ood.management_status status,
ool.item_msku msku,
ood.sku product,
ood.sku sku,
ool.order_line_quantity quantity_ordered,
oo.currency_code currency_code,
'MFN' ship_fulfillment,
ifnull(ood.shipping_amount,ifnull(esouw.shipping_cost,0)) shipping_price,
ood.amount sku_price,
ood.amount-ifnull(ood.discount,-ifnull(esouw.discount,0))+ifnull(ood.shipping_amount,ifnull(esouw.shipping_cost,0)) sku_sale,
ood.amount-ifnull(ood.discount,-ifnull(esouw.discount,0))+ifnull(ood.shipping_amount,ifnull(esouw.shipping_cost,0))-ifnull(ool.refund_total_price,0) sku_net_sale,
ifnull(ood.discount,-ifnull(esouw.discount,0)) promotion_discount, 
'' promotion_type_name,
0 returns,
oorla.create_time returns_date,
ool.refund_total_price>0 is_refund,
ool.refund_total_price refund,
ood.order_code order_code,
ood.logistics_channel_name logistics_channel_name,
ood.warehouse_name warehouse_name,
ood.delivery_status_name delivery_status_name,
ood.shipped_time shipped_time,
ood.logistics_name logistics_name,
ood.tracking_no tracking_no,
oo.shipping_address_address1 receive_address,
oo.shipping_address_address2 area,
ood.street street,
ood.house_number house_number,
oo.shipping_address_city city,
oo.shipping_address_state province,
oo.shipping_address_postal_code receive_postal_code,
oo.shipping_address_country country,
ood.receive_phone receive_phone,
oo.shipping_address_name buyer_name,
oo.customer_email_id buyer_email,
'待定' note,
'待定' warehouse_district,
oo.update_time update_date
from e_walmart.operation_order oo 
left join e_walmart.platform_market pm 
on oo.market_id = pm.id
left join (select distinct id id, fid,item_msku,order_line_quantity,refund_total_price, line_number from e_walmart.operation_order_line) ool
on oo.id = ool.fid 
left join e_walmart.operation_order_return_line oorla
on oo.id = oorla.fid
left join rs_ods.oms_order_delivery_v ood 
on ood.order_code = oo.so_order_code and ood.erp_order_line_no=ool.id
left join rs_dw.e_sale_order_upload_walmart esouw 
on oo.purchase_order_id = esouw.po_id and ool.item_msku = esouw.sku and ool.line_number = esouw.line_no 
where concat('fo-', ood.id) != 'fo-0' and oo.order_date>'2024-07-29' and oo.purchase_order_id in (select order_id from {{ df_1 }})
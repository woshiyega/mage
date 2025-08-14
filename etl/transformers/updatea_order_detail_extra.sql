-- Docs: https://docs.mage.ai/guides/sql-blocks
optimize table sale_order_detail;
truncate table sale_order_detail_extra;
insert into sale_order_detail_extra
select 
--eso.update_date,
--esoi.update_time ,
concat('oid-', toString(order_id)) id,
oi.platform_id sales_channel,--oi.platform_id sales_channel,
esi.shop_name shop_name,
cast(oi.erp_shop_id as Int64) shop_id,
oi.ordering_time purchase_date,
oi.ordering_market_time purchase_date_market,
if(oi.platform_id IN ('SHOPIFY', 'SHOPLINE', 'TEAPPLIX'), oi.platform_order_number, oi.platform_order_id) order_id,
case when oi.oms_order_status='VALID' then '待接单' when oi.oms_order_status='SHIPPED' then '已发货' end status,
oli.msku msku,
oli.sku product,
oli.sku sku,
oli.buy_quantity quantity_ordered,
oi.currency currency_code,
'MFN' ship_fulfillment,
0 shipping_price,
oli.product_unit_price sku_price,
oli.user_payment_amount sku_sale,
oli.user_payment_amount-ifnull(oli.refunded_total_amount,0) sku_net_sale,
--#if(oo.order_total_price>0, (ool.order_total_price  - ool.refund_total_price) * ofod.amount/oo.order_total_price, 0) `SKU净销售额`,
oi.discount_fee promotion_discount, 
'' promotion_type_name,
--(esoi.item_price*esoi.quantity_ordered-esoi.promotion_discount+esoi.item_tax+esoi.shipping_price+esoi.shipping_tax) `订单总金额`,
0 returns,
toDateTime('1970-01-01') returns_date,
oi.order_refund_status is_refund,
oi.refunded_total_amount refund,
--NULL `支付ID`,
--NULL `支付状态`,
--oso.payment_time `支付日期`,
--eso.payment_method `支付方式`,
--NULL `支付金额`,
'' order_code,
'' logistics_channel_name,
'' warehouse_name,
'' delivery_status_name,
toDateTime('1970-01-01') shipped_time,
oli.buyer_choose_logistics logistics_name,
oli.tracking_number tracking_no,
oi.receiver_address_detail1 receive_address,
oi.receiver_address_area area,
oi.receiver_address_street street,
oi.receiver_address_house_number house_number,
oi.receiver_address_city city,
oi.receiver_address_state province,
oi.receiver_address_post_code receive_postal_code,
oi.receiver_address_country country,
oi.receiver_mobile_phone receive_phone,
oi.buyer_account_name buyer_name,
oi.buyer_account_email buyer_email,
oi.buyer_message note,
'待定' warehouse_district,
oi.UPDATED_TIME update_date
from (SELECT * FROM e_multiplatform.order_info FINAL) oi 
left join (SELECT * FROM e_multiplatform.order_line_info FINAL) oli
on oi.id = oli.order_id 
left join rs_dw.erp_shop_info esi 
on oi.erp_shop_id=cast(esi.shop_id as String)
left join (SELECT * FROM rs_ods.oms_order_delivery_v FINAL) ood 
on (ood.source_code =  order_id) AND ood.source_line_no=oli.platform_order_line_id and ood.erp_order_line_no=oli.id 
where oli.line_performing_party=1 and oi.oms_order_status!='CANCELLED' and purchase_date_market>'2024-07-29' and order_id not in (select order_id from rs_ods.sale_order_detail final);
optimize table sale_order_detail;
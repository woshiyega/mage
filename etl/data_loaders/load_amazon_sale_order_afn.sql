-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
--eso.update_date,
--esoi.update_time ,
eso.sales_channel `在售平台`,
emk.name `店铺名称`,
eso.purchase_date `订单日期(北京)`,
toDateTime(eso.purchase_date, 'US/Pacific') `订单日期(市场)`,
eso.order_id `平台订单号`,
eosme.status `订单状态`,
esoi.seller_sku `MSKU`,
esoi.product `积家SKU`,
ood.sku `发货SKU`,
esoi.quantity_ordered `SKU发货数量`,
esoi.currency_code `币种`,
eso.ship_fulfillment ship_fulfillment,
esoi.item_price*esoi.quantity_ordered `SKU售价`,
--ofod.discount,
--ofod.unit_price,
--(esoi.item_price*esoi.quantity_ordered-esoi.promotion_discount+esoi.item_tax+esoi.shipping_price+esoi.shipping_tax) * ofod.amount/esoi.item_price `SKU销售额`, --税费需要去掉
esoi.item_price*esoi.quantity_ordered-esoi.promotion_discount+esoi.shipping_price `SKU销售额`,
--ofod.unit_price-ofod.discount+ofod.shipping_amount `SKU销售额1`,
--if(eso.ship_fulfillment='AFN', esoi.item_price-esoi.promotion_discount+esoi.shipping_price, ofod.unit_price-ofod.discount+ofod.shipping_amount) `SKU销售额`,
--(esoi.item_price*esoi.quantity_ordered-esoi.promotion_discount+esoi.shipping_price) * ofod.amount/esoi.item_price `SKU销售额`,
--(esoi.item_price*esoi.quantity_ordered-esoi.promotion_discount+esoi.item_tax+esoi.shipping_price+esoi.shipping_tax-esofr.price) * ofod.amount/esoi.item_price `SKU净销售额`,
esoi.item_price*esoi.quantity_ordered-esoi.promotion_discount+esoi.shipping_price-esofr.price `SKU净销售额`,
--esoi.promotion_discount * ofod.amount/esoi.item_price `促销折扣`,
esoi.promotion_discount `促销折扣`,
espte.promotion_type `折扣类型`,
--(esoi.item_price*esoi.quantity_ordered-esoi.promotion_discount+esoi.item_tax+esoi.shipping_price+esoi.shipping_tax) `订单总金额`,
eso.returns `是否退货`,
esor.return_date_time `退货日期`,
eso.refund `是否退款`,
esofr.price `退款总金额`,
--NULL `支付ID`,
--NULL `支付状态`,
--oso.payment_time `支付日期`,
--eso.payment_method `支付方式`,
--NULL `支付金额`,
ood.order_code `仓库发货ID`,
ood.logistics_channel_name `发货方式`,
ood.warehouse_name `发货仓库`,
ood.delivery_status_name `发货状态`,
ood.shipped_time `发货日期`,
ood.logistics_name `承运人`,
ood.tracking_no `物流跟踪单号`,
ood.address `收货地址名称`,
ood.area `配送地址1`,
ood.street `配送地址2`,
ood.house_number `配送地址3`,
ood.city `配送城市`,
ood.province `州或地区`,
ood.receive_postal_code `邮政编码`,
ood.country `国家/地区`,
ood.receive_phone `电话号码`,
eso.buyer_name `买家名称`,
eso.buyer_email `买家邮箱`,
'待定' `其他备注信息`,
'待定' `发货分区`,
eso.update_date `数据刷新时间`
from (select * from e_rsjc.e_sale_order final) eso 
left join (select * from e_rsjc.e_market final) emk
on eso.market_id=emk.id
left join (select fid, market_id, order_id, sum(price) price, sum(usd_price) usd_price from e_rsjc.e_sale_order_fee_refund group by fid, market_id, order_id) esofr
on eso.order_id = esofr.order_id
left join (select * from rs_ods.e_order_status_mapping_extra final) eosme
on eso.order_status = eosme.id 
left join (select * from e_rsjc.e_sale_order_item final) esoi 
on esoi.fid = eso.id 
left join (select * from e_rsjc.e_sale_order_returns final) esor
on esor.fid = eso.id
left join (select * from e_rsjc.e_sale_order_promotion final) esop
on esoi.promotion_id = esop.promotion_id
left join rs_ods.e_sale_promotion_type_extra espte
on esop.promotion_type = espte.id
left join oms_order_delivery ood 
on ood.source_code = eso.order_id
where eso.ship_fulfillment='AFN'
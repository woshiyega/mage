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
ofod.sku `发货SKU`,
esoi.quantity_ordered `SKU发货数量`,
esoi.currency_code `币种`,
eso.ship_fulfillment ship_fulfillment,
esoi.item_price `SKU售价`,
--ofod.discount,
--ofod.unit_price,
--(esoi.item_price*esoi.quantity_ordered-esoi.promotion_discount+esoi.item_tax+esoi.shipping_price+esoi.shipping_tax) * ofod.amount/esoi.item_price `SKU销售额`, --税费需要去掉
--esoi.item_price-esoi.promotion_discount+esoi.shipping_price `SKU销售额`,
esoi.item_price-esoi.promotion_discount+esoi.shipping_price `SKU销售额`,
--if(eso.ship_fulfillment='AFN', esoi.item_price-esoi.promotion_discount+esoi.shipping_price, ofod.unit_price-ofod.discount+ofod.shipping_amount) `SKU销售额`,
--(esoi.item_price*esoi.quantity_ordered-esoi.promotion_discount+esoi.shipping_price) * ofod.amount/esoi.item_price `SKU销售额`,
--(esoi.item_price*esoi.quantity_ordered-esoi.promotion_discount+esoi.item_tax+esoi.shipping_price+esoi.shipping_tax-esofr.price) * ofod.amount/esoi.item_price `SKU净销售额`,
esoi.item_price-esoi.promotion_discount+esoi.shipping_price-esofr.price `SKU净销售额`,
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
ofo.order_code `仓库发货ID`,
ofoli.logistics_channel_name `发货方式`,
ew.name `发货仓库`,
eodsm.delivery_status_name `发货状态`,
ofo.shipped_time `发货日期`,
ofoli.logistics_name `承运人`,
ofoli.tracking_no `物流跟踪单号`,
ofo.address `收货地址名称`,
ofo.area `配送地址1`,
ofo.street `配送地址2`,
ofo.house_number `配送地址3`,
ofo.city `配送城市`,
ofo.province `州或地区`,
ofo.receive_postal_code `邮政编码`,
ofo.country `国家/地区`,
ofo.receive_phone `电话号码`,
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
left join (select * from e_rsjc.oms_so_order final) oso
on oso.source_code = eso.order_id 
left join (select * from e_rsjc.oms_fo_order final where management_status !='DELETE') ofo 
on ofo.so_order_code = oso.order_code
left join (select * from e_rsjc.e_warehouse final) ew
on ofo.warehouse_id = ew.id
left join rs_ods.e_oms_devliery_status_mapping eodsm 
on ofo.delivery_status = eodsm.delivery_status 
left join (select * from e_rsjc.oms_fo_order_logistics_info final) ofoli
on ofo.order_code = ofoli.order_code
left join (select * from e_rsjc.oms_fo_order_detail final) ofod 
on ofod.order_code = ofo.order_code 
where eso.ship_fulfillment='MFN'
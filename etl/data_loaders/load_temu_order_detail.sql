select 
	o.data_source `数据源`,
	o.parent_order_sn `订单号`,
	o.order_sn `子订单号`,
	case when o.order_status=0 then '全部' when o.order_status=1 then '挂起中' when o.order_status=2 then '待发货' when o.order_status=3 then '已取消' when o.order_status=4 then '已发货' when o.order_status=5 then '已签收' when o.order_status=41 then '部分发货' when o.order_status=51 then '部分签收' end `订单状态`,
	o.quantity `商品件数`,
	os.product_sku_id `SKU ID`,
	os.ext_code `SKU货号`,
	osi.receipt_name `收货人姓名`,
	osi.mobile `收货人联系方式`,
	osi.address_line1 `详细地址1`,
	osi.address_line2 `详细地址2`,
	osi.address_line3 `详细地址3`,
	osi.region_name4  `区县`,
	osi.region_name3 `城市`,
	osi.region_name2 `省份`,
	osi.post_code `收货地址邮编`,
	osi.region_name1 `国家`,
	po.parent_order_time `订单创建时间`,
	po.parent_shipping_time `订单最晚发货时间`,
	s.store_name `店铺`,
	psp.supplier_price `供货价`,
	ppo.suggest_supply_price `建议价格`
from default.temu_parent_order po 
left join default.`temu_order` o
on po.parent_order_sn = o.parent_order_sn 
left join default.temu_order_sku os 
on o.order_sn = os.order_sn and o.parent_order_sn = os.parent_order_sn 
left join default.temu_order_shipping_info osi 
on o.parent_order_sn =osi.parent_order_sn 
left join default.store s
on po.store_number = s.store_number 
left join default.temu_product_supplier_price psp 
on psp.product_sku_id = os.product_sku_id and psp.product_id = os.product_id and po.store_number =psp.store_number 
left join default.temu_product_price_order ppo 
on ppo.product_sku_id = os.product_sku_id and ppo.store_number = po.store_number
where data_source ='SEMI'
--and `订单号`='PO-211-12596957880873621'
union all
select 
	o.data_source `数据源`,
	o.parent_order_sn `订单号`,
	o.order_sn `子订单号`,
	case when o.order_status=0 then '全部' when o.order_status=1 then '挂起中' when o.order_status=2 then '待发货' when o.order_status=3 then '已取消' when o.order_status=4 then '已发货' when o.order_status=5 then '已签收' when o.order_status=41 then '部分发货' when o.order_status=51 then '部分签收' end `订单状态`,
	o.quantity `商品件数`,
	o.sku_id `SKU ID`,
	ifnull(os.ext_code, tugs.sku_sn) `SKU货号`,
	osi.receipt_name `收货人姓名`,
	osi.mobile `收货人联系方式`,
	osi.address_line1 `详细地址1`,
	osi.address_line2 `详细地址2`,
	osi.address_line3 `详细地址3`,
	osi.region_name4  `区县`,
	osi.region_name3 `城市`,
	osi.region_name2 `省份`,
	osi.post_code `收货地址邮编`,
	osi.region_name1 `国家`,
	po.parent_order_time `订单创建时间`,
	po.parent_shipping_time `订单最晚发货时间`,
	s.store_name `店铺`,
	psp.supplier_price `供货价`,
	tugs.price `建议价格`
from default.temu_parent_order po 
left join default.`temu_order` o
on po.parent_order_sn = o.parent_order_sn 
left join default.temu_order_sku os 
on o.order_sn = os.order_sn and o.parent_order_sn = os.parent_order_sn 
-- left join temu_us_goods tug 
-- on o.goods_id =tug.id 
left join default.temu_us_goods_sku tugs 
on o.sku_id =tugs.id 
left join default.temu_order_shipping_info osi 
on o.parent_order_sn =osi.parent_order_sn 
left join default.store s
on po.store_number = s.store_number 
left join default.temu_product_supplier_price psp 
on psp.product_sku_id = o.sku_id and po.store_number =psp.store_number --  and psp.product_id = os.product_id
-- left join temu_product_price_order ppo 
-- on ppo.product_sku_id = os.product_sku_id and ppo.store_number = po.store_number
where data_source ='US'
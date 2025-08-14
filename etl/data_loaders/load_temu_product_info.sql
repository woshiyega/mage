-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
	s.store_name `店铺`,
	psu.product_id `商品SPU`,
	psu.product_skc_id `商品SKC`,
	--psc.id `商品SKC_bk`,
	psu.id `商品SKU ID`,
	psu.ext_code `SKU货号`,
	psc.ext_code `SPU货号`,
	psc.created_at `上架时间`,
	psc.skc_site_status `商品状态`, -- 枚举值待更新
	'' `异常原因`, -- 字段缺失
	siteName `经营站点`,
	-- psc.product_properties `商品属性`,
	psu.color `颜色`,
	psu.size `尺码/规格`,
	psu.virtual_stock `temu库存`,
	toDecimal128(ppo.supply_price/100, 8) `申报价格`,
	ppo.price_currency `价格币种`,
	arrayStringConcat(
		arrayFilter(
			x -> x IS NOT NULL, [pc1.cat_name, pc2.cat_name, pc3.cat_name, pc4.cat_name, pc5.cat_name, pc6.cat_name, pc7.cat_name, pc8.cat_name, pc9.cat_name, pc10.cat_name]),
			'>'
		) as `所属子类目`
from 
(
		select 
			JSONExtractString(bind_sites, 'siteName') as siteName, 
			JSONExtractString(bind_sites, 'siteId') as siteId, 
			* 
		from default.temu_product_skc psc 
		array join JSONExtractArrayRaw(ifnull(psc.bind_site_ids, '[]')) as bind_sites	
) psc
left join
(
	select 
			JSONExtractString(
				arrayElement(
					arrayFilter(
						x -> JSONExtractString(x, 'parentSpecName') = '颜色',
						JSONExtractArrayRaw(ifnull(psu.product_sku_spec_list, '[]'))
					),
					1
				),
				'specName'
			) as color
			,JSONExtractString(
				arrayElement(
					arrayFilter(
						x -> JSONExtractString(x, 'parentSpecName') = '尺码',
						JSONExtractArrayRaw(ifnull(psu.product_sku_spec_list, '[]'))
					),
					1
				),
				'specName'
			) as size
			,
			* 
		from default.temu_product_sku psu 
) psu
on psu.product_skc_id = psc.id
left join default.temu_product_price_order ppo 
on psu.id = ppo.product_sku_id and ppo.store_number=psu.store_number
left join default.store s 
on psu.store_number =s.store_number
-- left join product_supplier_price psp 
-- on psu.id=psp.product_sku_id and psu.product_skc_id=psp.product_skc_id and psu.store_number=psp.store_number
left join default.temu_product_cat pc1 
on psc.cat1_id = pc1.id
left join default.temu_product_cat pc2 
on psc.cat2_id = pc2.id
left join default.temu_product_cat pc3 
on psc.cat3_id = pc3.id
left join default.temu_product_cat pc4 
on psc.cat4_id = pc4.id
left join default.temu_product_cat pc5 
on psc.cat5_id = pc5.id
left join default.temu_product_cat pc6 
on psc.cat6_id = pc6.id
left join default.temu_product_cat pc7 
on psc.cat7_id = pc7.id
left join default.temu_product_cat pc8 
on psc.cat8_id = pc8.id
left join default.temu_product_cat pc9 
on psc.cat9_id = pc9.id
left join default.temu_product_cat pc10 
on psc.cat10_id = pc10.id
--where `店铺`='Innovate'
union all
select 
	s.store_name `店铺`,
	NULL `商品SPU`,  --美本没有SPU 商品 ID
	ug.id `商品SKC`,
	ugs.id `商品SKU_ID`,
	ugs.sku_sn `SKU货号`,
	ug.out_goods_sn `SPU货号`,
	ug.crt_time `商品创建时间`,
	ug.status_4_VO `商品状态`,
	NULL `异常原因`,
	NULL `经营站点`,
	splitByString('/', ifnull(ugs.spec_name, '/'))[1] as `颜色`,
	splitByString('/', ifnull(ugs.spec_name, '/'))[2]  `尺码/规格`,
	ug.quantity `temu库存`,
	ug.price  `申报价格`,
	ug.currency `价格币种`,
	pc.cat_name `所属子类目`
from default.temu_us_goods ug 
left join default.temu_us_goods_sku ugs 
on ug.id=ugs.goods_id 
left join default.store s 
on ug.store_number =s.store_number 
left join default.temu_product_cat pc 
on ug.cat_id =toString(pc.id)
-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
ep.sku sku, 
ep.name sku_name,
ep.title old_sku,
ep.description old_sku_name,
epp.code `spu`,
epp.name `spu_name`, 
ep.product_usage old_spu,
epc2.name category_level1, 
epc.name category_level2, 
epp.p_state, 
ep.add_date, 
replace(replace(SUBSTRING_INDEX(ep.remark, ' ', 1), '\n', ''), '\r', '') operation_manager,
ep.single_product_size_l product_size_l, 
ep.single_product_size_w product_size_w, 
ep.single_product_size_h product_size_h, 
ep.package_l package_l,
ep.package_w package_w,
ep.package_h package_h,
(ep.package_l + ep.package_w + ep.package_h) * 2 - GREATEST (ep.package_l, ep.package_w, ep.package_h) product_size_lwh, 
ep.single_product_net_weight product_net_weight, 
ep.package_weight package_weight, 
ep.update_time  update_time
from e_rsjc.e_product ep 
left join e_rsjc.e_parent_product_product eppp on ep.sku =eppp.product 
left join e_rsjc.e_parent_product epp on eppp.parent_product_code = epp.code 
left join e_rsjc.e_product_category epc on ep.category = epc.value 
left join e_rsjc.e_product_category epc2 on epc.parent_category = epc2.value
-- where ep.sku='SSS025-4A0D0'
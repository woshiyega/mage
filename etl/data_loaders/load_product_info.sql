-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
ep.sku sku, 
ep.sku_name,
ep.old_sku,
ep.old_sku_name,
ep.spu `spu`,
ep.spu_name `spu_name`, 
ep.old_spu,
ep.category_level1 category_level1, 
ep.category_level2 category_level2, 
pg.grade grade,
pm.maturity maturity, 
epsm.maturity sku_maturity,
ep.p_state, 
ps.seasonality seasonality,
ep.add_date, 
ep.operation_manager operation_manager,
ep.product_size_l product_size_l, 
ep.product_size_w product_size_w, 
ep.product_size_h product_size_h, 
ep.package_l package_l,
ep.package_w package_w,
ep.package_h package_h,
(ep.package_l + ep.package_w + ep.package_h) * 2 - GREATEST (ep.package_l, ep.package_w, ep.package_h) product_size_lwh, 
ep.product_net_weight product_net_weight, 
ep.package_weight package_weight, 
ep.update_time  update_time
from {{ df_1 }} ep 
left join rs_dw.e_product_grade pg on ep.spu = pg.spu 
left join rs_dw.e_product_maturity pm on ep.spu=pm.spu
left join rs_dw.e_product_sku_maturity epsm on ep.sku=epsm.sku
-- left join rs_dw.e_product_seasonality ps on ep.sku=ps.sku
left join rs_dw.e_product_seasonality_projection ps on ep.category_level2=ps.category_level2
-- left join rs_dw.vw_sku_first_up_date fd1 
-- on if( match(substr(ep.sku,1,11), '^\d{9}[0-9X][A-Za-z]$'), substr(ep.sku, 1, 10), ep.sku) = fd1.sku
-- left join rs_dw.vw_sku_first_up_date fd2
-- on if( match(substr(ep.old_sku,1,11), '^\d{9}[0-9X][A-Za-z]$'), substr(ep.old_sku, 1, 10), ep.old_sku) = fd2.sku
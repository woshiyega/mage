-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
  ep.sku sku,
  ep.sku_name sku_name,
  ep.old_sku old_sku,
  ep.old_sku_name old_sku_name,
  ep.spu spu,
  ep.spu_name spu_name,
  ep.old_spu old_spu,
  ep.category_level1 category_level1,
  ep.category_level2 category_level2,
  ep.grade grade,
  ep.maturity maturity,
  ep.sku_maturity sku_maturity,
  ep.p_state p_state,
  ep.seasonality seasonality,
  ep.add_date add_date,
  ep.operation_manager operation_manager,
  ep.product_size_l product_size_l,
  ep.product_size_w product_size_w,
  ep.product_size_h product_size_h,
  ep.package_l package_l,
  ep.package_w package_w,
  ep.package_h package_h,
  ep.product_size_lwh product_size_lwh,
  ep.product_net_weight product_net_weight,
  ep.package_weight package_weight,
  ep.update_time update_time,
  if( match(substr(ep.old_sku,1,11), '^\d{9}[0-9X][A-Za-z]$'), substr(ep.old_sku, 1, 10), ep.old_sku) as real_old_sku,
  COALESCE (b.first_up_date,c.first_up_date) first_up_date
from {{ df_1 }} ep 
left join rs_dw.vw_sku_first_up_date b 
on ep.sku = b.sku
left join rs_dw.vw_sku_first_up_date c
on real_old_sku = c.sku 
;
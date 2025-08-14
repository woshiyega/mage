-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
pi.sku sku, 
pi.name name, 
pi.spu spu, 
pi.spu_name spu_name,
pi.category_level1 category_level1, 
pi.category_level2 category_level2,
pg.grade grade, 
pm.maturity maturity, 
'' p_state, 
ps.seasonality seasonality,
pi.add_date add_date, 
pi.operation_manager operation_manager,
pi.single_product_size_l product_size_l, 
pi.single_product_size_w product_size_w, 
pi.single_product_size_h product_size_h,
pi.package_l package_l,
pi.package_w package_w,
pi.package_h package_h,
pi.size_lwh product_size_lwh,
pi.single_product_net_weight product_net_weight, 
pi.package_weight package_weight, 
pi.update_time update_time FROM {{ df_1 }} pi left join rs_dw.e_product_grade pg on pi.spu = pg.spu 
left join rs_dw.e_product_maturity pm on pi.spu=pm.spu
left join rs_dw.e_product_seasonality ps on pi.sku=ps.sku
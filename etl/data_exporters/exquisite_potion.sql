
insert into rs_dw.dws_cg_warehouse_shipping_sku_inventory_jdy(
    msku,
    product_id_combination_id,
    shipping_sku,
    shipping_sku_quantity,
    `shipping_sku1`,
    cg_west_usa,
    cg_east_usa,
    cg_midwest_usa,
    cg_south_usa,
	snapshot
)
    select
    msku,
    product_id_combination_id,
    shipping_sku,
    shipping_sku_quantity,
    `shipping_sku1`,
    if(isNaN(cg_west_usa) OR isInfinite(cg_west_usa), 0, toInt32(cg_west_usa)) AS cg_west_usa,
    if(isNaN(cg_east_usa) OR isInfinite(cg_east_usa), 0, toInt32(cg_east_usa)) AS cg_east_usa,
    if(isNaN(cg_midwest_usa) OR isInfinite(cg_midwest_usa), 0, toInt32(cg_midwest_usa)) AS cg_midwest_usa,
    if(isNaN(cg_south_usa) OR isInfinite(cg_south_usa), 0, toInt32(cg_south_usa)) AS cg_south_usa,
    '2025-03-06'
    from {{ df_1 }};
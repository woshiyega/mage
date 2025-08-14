-- Docs: https://docs.mage.ai/guides/sql-blocks
-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_dw.e_products_mapping;


insert into rs_dw.e_products_mapping
(
msku_create_date,
msku,
platform,
shop,
site,
product_type,
products_id,
spu,
products_name,
style_level,
project_leader,
commodity_manager,
msku_manager,
shipment_sku,
quantity_of_shipped_sku_items,
products_org,
first_level_category_name,
secondary_category_name,
seasonal,
accessory_products,
platform_code,
spu_production_level,
product_id_level,
complex_matching,
createtime,
spu_production_level_group
)select
created_date ,
msku,
platform,
shop,
site,
type,
commodity_id_combination_id,
commodity_spu,
commodity_name,
model_level ,
project_manager,
commodity_manager,
msku_manager,
shipping_sku,
shipping_sku_quantity,
product_group,
level_1_category ,
level_2_category ,
seasonal,
accessories,
platform_code,
spu_production_level ,
product_id_level ,
complex_matching,
createtime,
spu_production_level_group
-- from api_jdy.rsjc_msku_commodity_id_combination_id
-- where toDate(toTimeZone(toDateTime(dw_create_time), 'Asia/Shanghai')) =  (
--     SELECT max(toDate(toTimeZone(toDateTime(dw_create_time), 'Asia/Shanghai')))
--     FROM api_jdy.rsjc_msku_commodity_id_combination_id
-- )
from 
(
select * from (
select *, row_number() over(partition by msku, platform order by createtime desc)rn from 
api_jdy.rsjc_msku_commodity_id_combination_id
where toDate(toTimeZone(toDateTime(dw_create_time), 'Asia/Shanghai')) >=  (
    SELECT date_sub(max(toDate(toTimeZone(toDateTime(dw_create_time), 'Asia/Shanghai'))) ,1)
    FROM api_jdy.rsjc_msku_commodity_id_combination_id
)
)t
where rn = 1
)
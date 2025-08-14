-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_dw.product_cid_combination_mapping;
insert into rs_dw.product_cid_combination_mapping(
combination_id,
commodity_id,
combination_spu,
combination_name,
marketing_manager,
second_level_marketing_manager,
accessory_products,
complex_matching,
product_group,
first_category_name,
second_category_name,
seasonal,
commodity_spu,
commodity_quantity,
commodity_name,
is_stop,
style_level,
share_rate,
update_time
)
select
combination_id,
commodity_id,
combination_spu,
combination_name,
marketing_manager,
second_level_marketing_manager,
accessory_products,
complex_matching,
product_group,
first_category_name,
second_category_name,
seasonal,
commodity_spu,
if(isNaN(commodity_quantity),0,commodity_quantity),
commodity_name,
is_stop,
style_level,
share_rate,
updatetime
from {{df_1}}
-- Docs: https://docs.mage.ai/guides/sql-blocks
-- delete from rs_dw.product_cid_combination_mapping where `_id` not in (select `_id` from rs_dw.vw_cid_combination_mapping);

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
share_rate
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
commodity_quantity,
commodity_name,
is_stop,
style_level,
share_rate
from rs_dw.vw_cid_combination_mapping
;

optimize table rs_dw.product_cid_combination_mapping;
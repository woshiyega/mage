-- Docs: https://docs.mage.ai/guides/sql-blocks
-- SET allow_experimental_lightweight_delete = 1;

-- delete from rs_dw.product_commodity_spu_mapping where `_id` not in (select `_id` from rs_dw.vw_commodity_spu_mapping);

insert into rs_dw.product_commodity_spu_mapping(
product_spu,
commodity_spu,
product_spu_num,
is_same
)
select
product_spu,
commodity_spu,
product_spu_num,
is_same
from rs_dw.vw_commodity_spu_mapping
;

optimize table rs_dw.product_commodity_spu_mapping;
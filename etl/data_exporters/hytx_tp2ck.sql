-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_hytx_tuopan_fee_mid;
insert into rs_ods.logistics_hytx_tuopan_fee_mid (
    store_id,
    sku,
    link_id,
    system_time,
    quantity,
    weight
)   select 
    store_id,
    sku,
    link_id,
    system_time,
    quantity,
    weight
 from {{ df_1 }};

insert into rs_ods.logistics_hytx_tuopan_fee
select link_id, sku, sum(weight) weight, month_key, now()
from rs_ods.logistics_hytx_tuopan_fee_mid
group by link_id, sku, month_key
;

optimize table rs_ods.logistics_hytx_tuopan_fee;


-- optimize table rs_ods.logistics_hytx_tuopan_fee;
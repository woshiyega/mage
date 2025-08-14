-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_hytx_other_fee_mid;

insert into rs_ods.logistics_hytx_other_fee_mid (
    store_id,
    system_time,
    fee
)   select 
    store_id,
    system_time,
    fee
 from {{ df_1 }};

insert into rs_ods.logistics_hytx_other_fee
select store_id, month_key, sum(fee) fee, now()
from rs_ods.logistics_hytx_other_fee_mid
group by store_id, month_key
;

optimize table rs_ods.logistics_hytx_other_fee;
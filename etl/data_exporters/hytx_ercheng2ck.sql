-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_hytx_ercheng_fee_mid;

insert into rs_ods.logistics_hytx_ercheng_fee_mid (
    store_id,
    link_id,
    operation_time,
    fee,
    operation_type,
    fee_type
)   select 
    store_id,
    link_id,
    operation_time,
    fee,
    operation_type,
    fee_type
 from {{ df_1 }};

insert into rs_ods.logistics_hytx_ercheng_fee
select link_id, month_key, sum(fee) fee, now()
from rs_ods.logistics_hytx_ercheng_fee_mid
group by link_id, month_key
;

optimize table rs_ods.logistics_hytx_ercheng_fee;
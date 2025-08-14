-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_hytx_operation_fee_mid;

insert into rs_ods.logistics_hytx_operation_fee_mid (
    store_id,
    link_id,
    sku,
    system_time,
    fee,
    operation_type,
    fee_type
)   select 
    store_id,
    link_id,
    sku,
    system_time,
    fee,
    operation_type,
    fee_type
 from {{ df_1 }};

insert into rs_ods.logistics_hytx_operation_fee
select link_id, month_key, sum(fee) fee, now()
from rs_ods.logistics_hytx_operation_fee_mid
where operation_type in ('贴标费','订单处理费')
group by link_id, month_key
;

optimize table rs_ods.logistics_hytx_operation_fee;

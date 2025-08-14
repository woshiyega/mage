-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table logistics_hytx_receive_fee_mid;

insert into logistics_hytx_receive_fee_mid (
    store_id,
    link_id,
    biz_type,
    operation_type,
    fee_type,
    fee,
    operation_time,
    quote
)   select 
    store_id,
    link_id,
    biz_type,
    operation_type,
    fee_type,
    fee,
    operation_time,
    quote
 from {{ df_1 }};

insert into logistics_hytx_receive_fee
select store_id, link_id, sum(fee) as fee, substr(toString(operation_time),1,7) as month_key
, now() as _version
from logistics_hytx_receive_fee_mid
group by store_id, link_id, month_key
;

optimize table logistics_hytx_receive_fee;
-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_hytx_store_fee_mid;
insert into rs_ods.logistics_hytx_store_fee_mid (
    store_id,
    sku,
    charge_time,
    fee
)   select 
    store_id,
    sku,
    charge_time,
    fee
 from {{ df_1 }};

insert into rs_ods.logistics_hytx_store_fee
select sku, sum(fee) fee, month_key, now()
from rs_ods.logistics_hytx_store_fee_mid
group by sku, month_key
;

optimize table rs_ods.logistics_hytx_store_fee;

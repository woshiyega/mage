-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_foxridge_operate_fee_mid;

insert into rs_ods.logistics_foxridge_operate_fee_mid (
    date_key,
    order_no,
    tracking_no,
    sku,
    out_amount,
    fee_type,
    weight,
    store
)   select 
    date_key,
    order_no,
    tracking_no,
    sku,
    out_amount,
    fee_type,
    weight,
    store
 from {{ df_1 }};

insert into rs_ods.logistics_foxridge_operate_fee
select month_key, order_no, tracking_no, sku, sum(out_amount) out_amount, sum(weight) weight
, fee_type, store, now()
from rs_ods.logistics_foxridge_operate_fee_mid
group by month_key, order_no, tracking_no, sku, fee_type, store
;

optimize table rs_ods.logistics_foxridge_operate_fee;
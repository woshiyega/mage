-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_open_weicheng_fee_mid;
insert into rs_ods.logistics_open_weicheng_fee_mid (
    month_key,
    push_order_id,
    sku,
    fee
)   select 
    month_key,
    push_order_id,
    sku,
    fee
 from {{ df_1 }}
 ;

insert into rs_ods.logistics_open_weicheng_fee
select month_key, push_order_id, sku, sum(fee), now()
from rs_ods.logistics_open_weicheng_fee_mid
group by month_key, push_order_id, sku
;

optimize table rs_ods.logistics_open_weicheng_fee;
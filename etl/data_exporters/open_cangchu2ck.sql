-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_open_cangchu_fee_mid;
insert into rs_ods.logistics_open_cangchu_fee_mid (
    month_key,
    store_id,
    sku,
    amount
)   select 
    month_key,
    store_id,
    `SKU`,
    amount
 from {{ df_1 }}
 ;

insert into rs_ods.logistics_open_cangchu_fee
select month_key, sku, sum(amount), now()
from rs_ods.logistics_open_cangchu_fee_mid
group by month_key, sku
;

optimize table rs_ods.logistics_open_cangchu_fee;
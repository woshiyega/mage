-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_open_chucang_fee_mid;
insert into rs_ods.logistics_open_chucang_fee_mid (
    charge_date,
    sku,
    amount
)   select 
    charge_date,
    sku,
    amount
 from {{ df_1 }}
 ;

insert into rs_ods.logistics_open_chucang_fee
select substr(charge_date,1,7) month_key, sku, sum(amount), now()
from rs_ods.logistics_open_chucang_fee_mid
group by month_key, sku
;

optimize table rs_ods.logistics_open_chucang_fee;
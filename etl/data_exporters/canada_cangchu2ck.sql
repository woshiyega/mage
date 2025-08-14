-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_canada_cangchu_fee_mid;
insert into rs_ods.logistics_canada_cangchu_fee_mid (
    month_key,
    amount
)   select 
    month_key,
    amount
 from {{ df_1 }}
 ;

insert into rs_ods.logistics_canada_cangchu_fee
select month_key, sum(amount), now()
from rs_ods.logistics_canada_cangchu_fee_mid
group by month_key
;

optimize table rs_ods.logistics_canada_cangchu_fee;
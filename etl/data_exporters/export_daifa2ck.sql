-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_canada_daifa_fee_mid;
insert into rs_ods.logistics_canada_daifa_fee_mid (
    date_key,
    sku,
    fee
)   select 
    date_key,
    `SKU`,
    fee
 from {{ df_1 }}
 ;

insert into rs_ods.logistics_canada_daifa_fee
select substr(date_key,1,7) month_key, sku, sum(fee), now()
from rs_ods.logistics_canada_daifa_fee_mid
group by month_key, sku
;

optimize table rs_ods.logistics_canada_daifa_fee;
-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_canada_kuling_mid;
insert into rs_ods.logistics_canada_kuling_mid (
    month_key,
    sku,
    sku2,
    store_id,
    storage_age,
    stock_quantity
)   select 
    month_key,
    `SKU`,
    `SKU2`,
    store_id,
    storage_age,
    stock_quantity
 from {{ df_1 }}
 ;

insert into rs_ods.logistics_canada_kuling
select month_key, sku, sku2, store_id
, sum(storage_age), sum(stock_quantity), now()
from rs_ods.logistics_canada_kuling_mid
group by month_key, sku, sku2, store_id
;

optimize table rs_ods.logistics_canada_kuling;
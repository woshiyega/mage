-- Docs: https://docs.mage.ai/guides/sql-blocks
-- alter table rs_ods.logistics_huogui_rucang drop partition where (select month_key from {{df_1}});
truncate table rs_ods.logistics_huogui_rucang_mid;
insert into rs_ods.logistics_huogui_rucang_mid (
    container_id,
    actual_up_date,
    sku,
    quantity,
    month_key
)   select 
    container_id,
    actual_up_date,
    `SKU`,
    quantity,
    month_key
 from {{ df_1 }}
 ;

delete from rs_ods.logistics_huogui_rucang  where month_key in (select distinct month_key from  rs_ods.logistics_canada_kuling_mid);

insert into rs_ods.logistics_huogui_rucang (
    container_id,
    actual_up_date,
    sku,
    quantity,
    month_key
)   select 
    container_id,
    actual_up_date,
    sku,
    quantity,
    month_key
 from rs_ods.logistics_huogui_rucang_mid
 ;
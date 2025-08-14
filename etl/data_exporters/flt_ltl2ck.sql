-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_foxridge_ftl_ltl_fee_mid;
insert into rs_ods.logistics_foxridge_ftl_ltl_fee_mid (
    sku,
    c_id,
    quantity,
    amount,
    store,
    month_key
)   select 
    sku,
    c_id,
    quantity,
    amount,
    store,
    month_key
 from {{ df_1 }}
 ;

delete from rs_ods.logistics_foxridge_ftl_ltl_fee  where month_key in (select distinct month_key from  rs_ods.logistics_foxridge_ftl_ltl_fee_mid);

insert into rs_ods.logistics_foxridge_ftl_ltl_fee (
    sku,
    c_id,
    quantity,
    amount,
    store,
    month_key
)   select 
    sku,
    c_id,
    quantity,
    amount,
    store,
    month_key
 from rs_ods.logistics_foxridge_ftl_ltl_fee_mid
 ;
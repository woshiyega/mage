-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_canada_up_fee_mid;
insert into rs_ods.logistics_canada_up_fee_mid (
    store_no,
    pay_amount,
    month_key
)   select 
    store_no,
    pay_amount,
    month_key
 from {{ df_1 }}
 ;

delete from rs_ods.logistics_canada_up_fee  where month_key in (select distinct month_key from  rs_ods.logistics_canada_up_fee_mid);

insert into rs_ods.logistics_canada_up_fee (
    store_no,
    pay_amount,
    month_key
)   select 
    store_no,
    pay_amount,
    month_key
 from rs_ods.logistics_canada_up_fee_mid
 ;
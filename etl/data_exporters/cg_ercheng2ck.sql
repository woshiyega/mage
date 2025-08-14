-- Docs: https://docs.mage.ai/guides/sql-blocks
-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.logistics_cg_ercheng_fee (
    acn,
    charge_amount,
    charge_date,
    event_date,
    month_key
)   select 
    acn,
    charge_amount,
    charge_date,
    event_date,
    month_key
 from {{ df_1 }}
 ;

optimize table rs_ods.logistics_cg_ercheng_fee;
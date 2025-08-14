-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.logistics_foxridge_tuopan_fee (
    date_key,
    fee_type,
    out_amount,
    store
)   select 
    date_key,
    fee_type,
    out_amount,
    store
 from {{ df_1 }}
;

optimize table rs_ods.logistics_foxridge_tuopan_fee;
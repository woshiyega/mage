-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.logistics_ercheng_zhuanyun_fee (
    month_key,
    shipping_no,
    sku,
    quantity
)   select 
    month_key,
    shipping_no,
    sku,
    quantity
 from {{ df_1 }}
;

optimize table rs_ods.logistics_ercheng_zhuanyun_fee;
-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.logistics_canada_weicheng_fee (
    month_key,
    send_date,
    order_no,
    order_item_id,
    sku,
    msku,
    tracking_no,
    amount
)   select 
    month_key,
    send_date,
    order_no,
    order_item_id,
    sku,
    msku,
    tracking_no,
    amount
 from {{ df_1 }}
 ;

optimize table rs_ods.logistics_canada_weicheng_fee;
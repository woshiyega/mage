truncate table rs_ods.logistics_foxridge_operate_yjdf_fee_mid;

insert into rs_ods.logistics_foxridge_operate_yjdf_fee_mid (
    date_key,
    order_no,
    tracking_no,
    sku,
    amount
)   select 
    date_key,
    order_no,
    tracking_no,
    sku,
    amount
 from {{ df_1 }};

insert into rs_ods.logistics_foxridge_operate_yjdf_fee
select month_key, order_no, tracking_no, sku, sum(amount) amount, now()
from rs_ods.logistics_foxridge_operate_yjdf_fee_mid
group by month_key, order_no, tracking_no, sku
;

optimize table rs_ods.logistics_foxridge_operate_yjdf_fee;
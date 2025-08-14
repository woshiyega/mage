-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_ods.logistics_foxridge_ercheng_fee_mid;

insert into rs_ods.logistics_foxridge_ercheng_fee_mid (
    date_key,
    shipping_no,
    price
)   select 
    date_key,
    shipping_number,
    price
 from {{ df_1 }};

insert into rs_ods.logistics_foxridge_ercheng_fee
select month_key, shipping_no, sum(price), now()
from rs_ods.logistics_foxridge_ercheng_fee_mid
group by month_key, shipping_no
;

optimize table rs_ods.logistics_foxridge_ercheng_fee;
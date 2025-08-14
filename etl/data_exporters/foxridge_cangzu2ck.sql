truncate table rs_ods.logistics_foxridge_cangchu_fee_mid;

insert into rs_ods.logistics_foxridge_cangchu_fee_mid (
    store_id,
    sku,
    fee_time,
    fee
)   select 
    store_id,
    sku,
    fee_time,
    fee
 from {{ df_1 }};

insert into rs_ods.logistics_foxridge_cangchu_fee
select store_id, month_key, sku, sum(fee) fee, now()
from rs_ods.logistics_foxridge_cangchu_fee_mid
group by store_id, month_key, sku
;

optimize table rs_ods.logistics_foxridge_cangchu_fee;
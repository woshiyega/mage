-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.pvp_sample_order_pos_jdy(
    
     _id,
    creator,
    updater,
    deleter,
    create_time,
    update_time,
    delete_time,
    pr_sku,
    supplier_part_number,
    po,
    order_qty,
    order_date,
    app_id,
    entry_id,
    _version,
    is_deleted
)
   
select 
_id,
creator,
updater,
deleter,
createtime ,
updatetime,
deletetime,
pr_sku,
supplier_part_number,
po,
order_qty,
order_date,
appid,
entryid,
(toUnixTimestamp(now()) * 1000000000), 
0
from {{ df_1 }};

optimize table rs_ods.pvp_sample_order_pos_jdy;
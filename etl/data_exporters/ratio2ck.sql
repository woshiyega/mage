-- Docs: https://docs.mage.ai/guides/sql-blocks

truncate table rs_ods.product_combine_share_rate_jdy;
insert into rs_ods.product_combine_share_rate_jdy(
   _id,
   creator,
   updater,
   deleter,
   create_time,
   update_time,
   delete_time,
   combine_id,
   product_id,
   share_rate,
   appid,
   entryid, 
   _version,
   is_deleted
)
select
_id,
creator,
updater,
deleter,
createtime,
updatetime,
deletetime,
combine_id,
product_id,
share_rate,
appid,
entryid, 
(toUnixTimestamp(now()) * 1000000000) + toUnixTimestamp(updatetime), 
0
from {{ df_1 }};


optimize table rs_ods.product_combine_share_rate_jdy;
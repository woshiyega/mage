-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.product_category_jdy(
   _id,
   creator,
   updater,
   deleter,
   create_time,
   update_time,
   delete_time,
   product_group,
   first_level_category_code,
   first_level_category_name,
   first_level_category_code_name,
   secondary_category_code,
   secondary_category_name,
   secondary_category_code_name,
   category_code,
   seasonal,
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
if(empty(createtime),NULL,toTimeZone(parseDateTimeBestEffortOrNull(createtime), 'Asia/Shanghai')) createtime,
if(empty(updatetime),NULL,toTimeZone(parseDateTimeBestEffortOrNull(updatetime), 'Asia/Shanghai')) updatetime,
if(empty(deletetime),NULL,toTimeZone(parseDateTimeBestEffortOrNull(deletetime), 'Asia/Shanghai')) deletetime,
product_group,
first_level_category_code,
first_level_category_name,
first_level_category_code_name,
secondary_category_code,
secondary_category_name,
secondary_category_code_name,
category_code,
seasonal,
appid,
entryid,
(toUnixTimestamp(now()) * 1000000000), 
    0
from {{ df_1 }};

optimize table rs_ods.product_category_jdy;
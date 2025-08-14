-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.product_spu_level_jdy(
   _id_x,
   _id_y,
   creator,
   updater,
   deleter,
   create_time,
   update_time,
   delete_time,
   `update`,
   flowstate,
   update_person,
   product_spu,
   style_level,
   project_leader,
   notes,
   appid,
   entryid,
   _version,
   is_deleted
)
  select
   _id_x,
   _id_y,
   creator,
   updater,
   deleter,
    if(empty(createtime),NULL,toTimeZone(parseDateTimeBestEffortOrNull(createtime), 'Asia/Shanghai')) AS createtime,
    if(empty(updatetime),NULL,toTimeZone(parseDateTimeBestEffortOrNull(updatetime), 'Asia/Shanghai')) AS updatetime,
    if(empty(deletetime),NULL,toTimeZone(parseDateTimeBestEffortOrNull(deletetime), 'Asia/Shanghai')) AS deletetime,
   `update`,
   flowstate,
   update_person,
   product_spu,
   style_level,
   project_leader,
   notes,
   appid,
   entryid,
   (toUnixTimestamp(now()) * 1000000000), 
   0 
   from {{ df_1 }};

   optimize table rs_ods.product_spu_level_jdy;
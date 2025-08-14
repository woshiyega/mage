insert into rs_ods.product_id_level_jdy(
    _id,
    creator,
    updater,
    deleter,
    create_time,
    update_time,
    delete_time,
    flowstate,
    update,
    product_id,
    product_id_level,
    project_manager,
    remark,
    appid,
    entryid,
    _version,
    is_deleted  
)
select
_id_y,
creator,
updater,
deleter,
if(empty(createtime),NULL,toTimeZone(parseDateTimeBestEffortOrNull(createtime), 'Asia/Shanghai')) createtime,
if(empty(updatetime),NULL,toTimeZone(parseDateTimeBestEffortOrNull(updatetime), 'Asia/Shanghai')) updatetime,
if(empty(deletetime),NULL,toTimeZone(parseDateTimeBestEffortOrNull(deletetime), 'Asia/Shanghai')) deletetime,
flowstate,
if(empty(update),NULL,toTimeZone(parseDateTimeBestEffortOrNull(update), 'Asia/Shanghai')) update,
product_id,
product_id_level,
project_manager,
remark,
appid,
entryid,
(toUnixTimestamp(now()) * 1000000000), 
0 
from {{ df_1 }};
optimize table rs_ods.product_id_level_jdy;
-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.wv_identification_jdy(
    
     _id,
    creator,
    updater,
    deleter,
    create_time,
    update_time,
    delete_time,
    `update`,
    wf_sku,
    wv_identification,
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
createtime ,
updatetime,
deletetime,
`update`,
wf_sku,
wv_identification,
appid,
entryid,
(toUnixTimestamp(now()) * 1000000000), 
0
from {{ df_1 }};

optimize table rs_ods.wv_identification_jdy;
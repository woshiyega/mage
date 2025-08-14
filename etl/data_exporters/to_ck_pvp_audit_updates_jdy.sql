-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.pvp_audit_updates_jdy(
    
     _id,
    creator,
    updater,
    deleter,
    create_time,
    update_time,
    delete_time,
    date_added,
    classname,
    wayfair_sku,
    supplier_part_number,
    pass_fail,
    quality_problem,
    product_tag_improvements,
    video_imagery_improvements,
    price_score,
    quality_score,
    value_score,
    wayfair_verified_eligibility,
    eligibility_barriers,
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
date_added,
classname,
wayfair_sku,
supplier_part_number,
pass_fail,
quality_problem,
product_tag_improvements,
video_imagery_improvements,
price_score,
quality_score,
value_score,
wayfair_verified_eligibility,
eligibility_barriers,
appid,
entryid,
(toUnixTimestamp(now()) * 1000000000), 
0
from {{ df_1 }};

optimize table rs_ods.pvp_audit_updates_jdy;
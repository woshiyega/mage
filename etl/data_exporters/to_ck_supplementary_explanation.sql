-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.abnormal_shipment_sku_description_jdy(
    _id,
    creator,
    updater,
    deleter,
    create_time,
    update_time,
    delete_time,
    shipment_sku,
    supplementary_explanation,
    appid,
    entryid,
    _version,
    is_deleted
)
   SELECT 
    _id,
    creator,
    updater,
    deleter,
    if(
        empty(createtime),
        NULL,
        toTimeZone(parseDateTimeBestEffortOrNull(createtime), 'Asia/Shanghai')
    ) AS  createtime,
    if(
        empty(updatetime),
        NULL,
        toTimeZone(parseDateTimeBestEffortOrNull(updatetime), 'Asia/Shanghai')
    ) AS  updatetime,
    if(
        empty(deletetime),
        NULL,
        toTimeZone(parseDateTimeBestEffortOrNull(deletetime), 'Asia/Shanghai')
    ) AS deletetime,
    shipment_sku,
    supplementary_explanation,
    appid,
    entryid,
    (toUnixTimestamp(now()) * 1000000000), 
    0 
FROM {{ df_1 }};
optimize table rs_ods.abnormal_shipment_sku_description_jdy; 
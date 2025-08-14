-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.offline_split_order_form_jdy(
    creator,
    updater,
    deleter,
    create_time,
    update_time,
    delete_time,
    msku,
    shipment_sku,
    quantity_of_shipped_sku_items,
    _id,
    app_id,
    entry_id,
    _version,
    is_deleted
)   select
    creator,
    updater,
    deleter,
    if(empty(createtime),NULL,toTimeZone(parseDateTimeBestEffortOrNull(createtime), 'Asia/Shanghai')) AS createtime,
    if(empty(updatetime),NULL,toTimeZone(parseDateTimeBestEffortOrNull(updatetime), 'Asia/Shanghai')) AS updatetime,
    if(empty(deletetime),NULL,toTimeZone(parseDateTimeBestEffortOrNull(deletetime), 'Asia/Shanghai')) AS deletetime,
    msku,
    shipment_sku,
    quantity_of_shipped_sku_items,
    _id,
    appid,
    entryid,
    (toUnixTimestamp(now()) * 1000000000), 
    0 
    from {{ df_1 }};


optimize table rs_ods.offline_split_order_form_jdy;
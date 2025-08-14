-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.pricing_jdy(
     _id,
    creator,
    updater,
    deleter,
    create_time,
    update_time,
    delete_time,
    supplier_part_number,
    sku,
    brand_catalog,
    retail_price,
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
    createtime,
    updatetime,
    deletetime,
    supplier_part_number,
    sku,
    brand_catalog,
    retail_price,
    appid,
    entryid,
    (toUnixTimestamp(now()) * 1000000000), 
    0
from {{ df_1 }};

optimize table rs_ods.pricing_jdy;
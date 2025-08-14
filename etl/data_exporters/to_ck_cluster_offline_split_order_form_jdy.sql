-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.products_offline_split_order_form_jdy(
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
    create_time,
    update_time,
    delete_time,
    msku,
    shipment_sku,
    quantity_of_shipped_sku_items,
    _id,
    app_id,
    entry_id,
    (toUnixTimestamp(now()) * 1000000000), 
    0 
    from {{ df_1 }};


optimize table rs_ods.products_offline_split_order_form_jdy;
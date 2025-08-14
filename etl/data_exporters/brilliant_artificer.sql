-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into api_jdy.composite_part_number(
    creator,
    updater,
    deleter,
    create_time,
    update_time,
    delete_time,
    composite_sku,
    composite_product_name,
    composite_supplier_part_number,
    component_sku,
    component_supplier_part_number,
    quantity,
    _id,
    app_id,
    entry_id,
    `_version`,
    `is_deleted`
)   select
    creator,
    updater,
    deleter,
    create_time,
    update_time,
    delete_time,
    composite_sku,
    composite_product_name,
    composite_supplier_part_number,
    component_sku,
    component_supplier_part_number,
    quantity,
    _id,
    app_id,
    entry_id,
    (toUnixTimestamp(now()) * 1000000000), 
    0
from {{ df_1 }};

optimize table api_jdy.composite_part_number;
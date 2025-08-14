-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.order_accessories_part_info(
    order_id,
    part_id,
    accessories,
    part,
    quantity,
    unit,
    create_time,
    update_time,
    _version,
    is_deleted
)
select
    order_id,
    part_id,
    accessories,
    part,
    toString(quantity),
    unit,
    create_time,
    update_time,
    (toUnixTimestamp(now()) * 1000000000) + toUnixTimestamp(update_time),
    0
from {{ df_1 }};

optimize table rs_dw.order_accessories_part_info;
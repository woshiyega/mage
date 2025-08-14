-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.dim_spu_lifecycle (
    `SPU`,
    `current_stage`,
    `current_stage_name`,
    `update_time`,
    _version
)
select
    `SPU`,
    `current_stage`,
    `current_stage_name`,
    now() `update_time`,
    (toUnixTimestamp(now()) * 1000000000) + toUnixTimestamp(update_time) _version
from {{ df_1 }};

optimize table rs_dw.dim_spu_lifecycle;
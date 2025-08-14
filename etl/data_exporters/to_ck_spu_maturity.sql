-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
    `spu`,
    `maturity`,
    `operator_name`,
    `created_at`,
    `updated_at`,
    toUnixTimestamp(now())*1000000000+toUnixTimestamp(updated_at),
    0
from {{ df_1 }};
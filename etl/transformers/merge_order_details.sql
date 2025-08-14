-- Docs: https://docs.mage.ai/guides/sql-blocks
select * from (
    select * from {{ df_1 }}
    union all
    select * from {{ df_2 }}
    union all
    select * from {{ df_3 }}
) sales_order
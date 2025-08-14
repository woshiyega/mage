-- Docs: https://docs.mage.ai/guides/sql-blocks
select * from (
    select * from {{ df_1 }}
    union all
    select * from {{ df_2 }}
) a
-- where a.review_id = '7241317927457760000'
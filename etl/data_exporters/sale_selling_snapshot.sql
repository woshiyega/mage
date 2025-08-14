-- Docs: https://docs.mage.ai/guides/sql-blocks
select now() snapshot_day, a.* from {{ df_1 }} a
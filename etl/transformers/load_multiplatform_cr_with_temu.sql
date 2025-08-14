-- Docs: https://docs.mage.ai/guides/sql-blocks
select order_id from {{ df_1 }}
union all 
select order_id from temu_change_records
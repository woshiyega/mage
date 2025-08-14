-- Docs: https://docs.mage.ai/guides/sql-blocks
alter table sale_order_detail delete where order_id in (select order_id from {{ df_1 }})
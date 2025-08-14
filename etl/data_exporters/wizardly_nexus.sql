-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT 'e_products_pid_msku_modify',data_id,toDate(now()) FROM {{ df_1 }}
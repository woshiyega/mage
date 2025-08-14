-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT 'e_products_pid_Information_update',data_id,toDate(now()) FROM {{ df_1 }}
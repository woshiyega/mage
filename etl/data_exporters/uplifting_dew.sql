-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT 'e_products_beginning_pid_msku',data_id,toDate(now()) FROM {{ df_1 }}
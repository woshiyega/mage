-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT 'e_products_newadd_output',data_id,toDate(now()) FROM {{ df_1 }}
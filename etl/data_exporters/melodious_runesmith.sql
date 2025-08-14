-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT 'e_products_category',data_id,toDate(now()) FROM {{ df_1 }}
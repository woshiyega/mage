-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT 'e_products_commodity_details',data_id,toDate(now()) FROM {{ df_1 }}
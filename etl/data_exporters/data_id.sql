-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT 'e_products_pid_sku_mapping_new',data_id,toDate(now()) FROM {{ df_1 }}

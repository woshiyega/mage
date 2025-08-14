-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT data_id 
        FROM e_jdy_dataid 
        WHERE app_name = 'e_products_commodity_details' AND update_time = yesterday()
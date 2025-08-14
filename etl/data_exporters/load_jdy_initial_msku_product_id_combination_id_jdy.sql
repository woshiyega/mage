-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT data_id 
        FROM rs_ods.e_jdy_dataid 
        WHERE app_name = 'e_products_beginning_pid_msku' AND update_time =  yesterday()
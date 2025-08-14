-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.e_jdy_dataid(app_name,data_id,update_time)
SELECT 'e_products_pid_output',data_id,toDate(now()) FROM {{ df_1 }}

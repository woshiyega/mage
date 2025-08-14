-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.product_pid_cid_msku_mapping
SELECT * FROM {{ df_1 }}
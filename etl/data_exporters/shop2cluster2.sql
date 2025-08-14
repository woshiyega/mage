-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.erp_shop_info
select * from {{ df_1 }}
;

optimize table rs_dw.erp_shop_info;
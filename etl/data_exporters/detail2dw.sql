-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.sale_order_detail_msku
select * from {{ df_1 }}
-- where `id` not in ('A-0','W-0','M-0')
;

optimize table rs_dw.sale_order_detail_msku;
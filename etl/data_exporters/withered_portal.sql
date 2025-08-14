-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.e_products_mapping
select *
from {{ df_1 }}
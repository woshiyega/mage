-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.mapping_dc (
    id,
    categorycat,
    table_name
)   select ID, categorycat, table_name from {{ df_1 }};

optimize table rs_dw.mapping_dc;
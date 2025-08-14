-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into product_spu_info (
    spu,
    spu_name,
    grade,
    maturity,
    update_time,
    _version
)   select 
    spu,
    spu_name,
    grade,
    maturity,
    update_time,
    toUnixTimestamp(now())*1000000000+toUnixTimestamp(update_time)
 from {{ df_1 }}
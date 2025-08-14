-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.e_products_beginning_pid_msku(
msku,
products_id,
platform,
platform_code,
store,
store_code,
site,
site_code,
marketing_manager,
secondary_marketing_manager,
update_time,
create_date,
_version,
is_deleted
)
SELECT 
msku,
products_id,
platform,
platform_code,
store,
store_code,
site,
site_code,
marketing_manager,
secondary_marketing_manager,
update_time,
create_date,
(toUnixTimestamp(now()) * 1000000000), 
0
FROM {{ df_1 }};
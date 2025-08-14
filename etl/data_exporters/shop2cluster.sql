-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.erp_shop_info
select shop_id
, shop_name
, sales_channel
, site_name 
, toUnixTimestamp(now()) * 1000000000
, 0
from {{ df_1 }}
;

optimize table rs_dw.erp_shop_info;
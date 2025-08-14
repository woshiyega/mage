-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.e_sale_push_order_detail(
`id`,
`ship_date`,
`order_id`,
`order_item_id`,
`msku`,
`sku`,
`quantity`,
`type`,
`storehouse`,
`tracking_no`,
`logistics_channel`
)
select 
`id`,
`date`,
`order_id`,
'',
`msku`,
`sku`,
`quantity`,
`type`,
`storehouse`,
`tracking_no`,
-- if(isNaN(`logistics_channel`),'',toString(`logistics_channel`))
`logistics_channel`
from {{ df_1 }}
;

optimize table rs_ods.e_sale_push_order_detail;
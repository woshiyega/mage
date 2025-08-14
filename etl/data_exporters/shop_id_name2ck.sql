
-- truncate table rs_dw.erp_shop_info;

insert into  rs_dw.erp_shop_info
select ta.shop_id as shop_id
, concat(shop_name,':',site_name) as shop_name
, source_channel as sales_channel
, if(shop_country_code = '', tb.site_name, shop_country_code) as site_name
, toUnixTimestamp(now()) * 1000000000
, 0
from 
(
  select shop_id, shop_name, source_channel, shop_country_code from 
  (
  select shop_id, shop_name, source_channel, shop_country_code, row_number() over(partition by shop_id order by id desc)rn from e_rsjc.oms_so_order
  )
  where rn=1
)ta 
left join 
(select shop_id, site_name from rs_dw.erp_shop_info final) tb
on ta.shop_id = tb.shop_id
where source_channel != 'AMAZON'

union all 

select id, concat(m.alias,':',UPPER(splitByChar('-', COALESCE(m.name,''))[2])) shop_name
, 'AMAZON' as souce_channel
, UPPER(splitByChar('-', COALESCE(m.name,''))[2]) as site_name 
, toUnixTimestamp(now()) * 1000000000
, 0
from e_rsjc.e_market m final
;

optimize table rs_dw.erp_shop_info;
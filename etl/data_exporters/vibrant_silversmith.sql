insert into rs_dw.dws_inventory_goods_inventory_day
select  
    country,
    warehouse_id,
    area,
    area_id,
    warehouse_name,
    g_name,
    overseas_warehouse_code,
    shipped_sku,
    sellable,
    not_for_sale,
    total_in_warehouse,
    In_maritime_shipping,
    secondary_transfer,
    arrived_at_warehouse_but_not_shelved,
    total_in_transit,
    snapshot,
    data_souce
from(
SELECT  '美国' country,'FBA仓' area,'10000009' area_id,'FBA仓' warehouse_name,
'' g_name,'' overseas_warehouse_code,'2' warehouse_id,iasj.sku shipped_sku,toInt32(fba_fulfillable_inventory) sellable,
toInt32('0') not_for_sale,toInt32(fba_fulfillable_inventory) total_in_warehouse, toInt32(ittsj.number_of_pieces) In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32(ittsj.number_of_pieces) total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy' data_souce
from rs_ods.inventory_america_statistics_jdy iasj
left join (select * from rs_ods.In_transit_tracking_jdy where status='未上架' and warehouse='FBA仓' ) ittsj
on iasj.sku=ittsj.sku and iasj.snapshot=ittsj.snapshot 
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY) 
union all
SELECT  '美国' country,'美东' area,'10000001' area_id,'HYTX美东新泽西仓-011仓' warehouse_name,
'互易仓:互易11号仓' g_name,'NJ-1950' overseas_warehouse_code,'98' warehouse_id,iasj.sku shipped_sku,toInt32(if(empty(nj_1950),'0',nj_1950)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(nj_1950),'0',nj_1950)) total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT '美国' AS country,'美东' AS area,'10000001' AS area_id,'HYTX美东新泽西仓-019仓' AS warehouse_name,'互易仓:互易19仓' AS g_name,'HYTX19' AS overseas_warehouse_code,
'102' AS warehouse_id,iasj.sku AS shipped_sku,toInt32(if(empty(iasj.hytx19), '0', iasj.hytx19)) AS sellable,toInt32('0') AS not_for_sale,
toInt32(if(empty(iasj.hytx19), '0', iasj.hytx19)) AS total_in_warehouse,toInt32(ittsj_agg.In_maritime_shipping) AS In_maritime_shipping,
toInt32('0') AS secondary_transfer,toInt32(ittsj_agg.arrived_at_warehouse_but_not_shelved) AS arrived_at_warehouse_but_not_shelved,
toInt32(ittsj_agg.total_in_transit) AS total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy&In_transit_tracking_jdy'
FROM rs_ods.inventory_america_statistics_jdy iasj
LEFT JOIN (
SELECT sku,snapshot,SUM(CASE WHEN status = '未上架' AND warehouse = 'HYTX19' THEN number_of_pieces ELSE 0 END) AS In_maritime_shipping,
SUM(CASE WHEN status = '到仓未上架' AND warehouse = 'HYTX19' THEN number_of_pieces ELSE 0 END) AS arrived_at_warehouse_but_not_shelved,
SUM(CASE WHEN status IN ('到仓未上架', '未上架') AND warehouse = 'HYTX19' THEN number_of_pieces ELSE 0 END) AS total_in_transit
FROM rs_ods.In_transit_tracking_jdy
GROUP BY sku, snapshot) ittsj_agg
ON iasj.sku = ittsj_agg.sku AND iasj.snapshot = ittsj_agg.snapshot
WHERE iasj.snapshot = toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美东' area,'10000001' area_id,'HYTX美东新泽西仓-20A仓' warehouse_name,
'互易仓:互易20A仓' g_name,'HYTX20' overseas_warehouse_code,'103' warehouse_id,iasj.sku shipped_sku,toInt32(if(empty(hytx20),'0',hytx20)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(hytx20),'0',hytx20)) total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美东' area,'10000001' area_id,'美东MNR1(OPEN-E仓）' warehouse_name,
'开仓了:MNR1' g_name,'MNR1' overseas_warehouse_code,'94' warehouse_id,iasj.sku shipped_sku,toInt32(if(empty(mnr1),'0',mnr1)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(mnr1),'0',mnr1)) total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT '美国' AS country,'美东' AS area,'10000001' AS area_id,'美东新泽西仓-ALNJ仓' AS warehouse_name,'互易-孟菲斯:ALNJ1' AS g_name,'Amerlife NJ' AS overseas_warehouse_code,
'106' AS warehouse_id,iasj.sku AS shipped_sku,toInt32(if(empty(iasj.amerlife_nj),'0',iasj.amerlife_nj)) AS sellable,toInt32('0') AS not_for_sale,
toInt32(if(empty(iasj.amerlife_nj),'0',iasj.amerlife_nj)) AS total_in_warehouse,toInt32(ittsj_agg.In_maritime_shipping) AS In_maritime_shipping,
toInt32('0') AS secondary_transfer,toInt32(ittsj_agg.arrived_at_warehouse_but_not_shelved) AS arrived_at_warehouse_but_not_shelved,
toInt32(ittsj_agg.total_in_transit) AS total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy&In_transit_tracking_jdy'
FROM rs_ods.inventory_america_statistics_jdy iasj
LEFT JOIN (
SELECT sku,snapshot,SUM(CASE WHEN status = '未上架' AND warehouse = 'Amerlife NJ' THEN number_of_pieces ELSE 0 END) AS In_maritime_shipping,
SUM(CASE WHEN status = '到仓未上架' AND warehouse = 'Amerlife NJ' THEN number_of_pieces ELSE 0 END) AS arrived_at_warehouse_but_not_shelved,
SUM(CASE WHEN status IN ('到仓未上架', '未上架') AND warehouse = 'Amerlife NJ' THEN number_of_pieces ELSE 0 END) AS total_in_transit
FROM rs_ods.In_transit_tracking_jdy
GROUP BY sku, snapshot) ittsj_agg
ON iasj.sku = ittsj_agg.sku AND iasj.snapshot = ittsj_agg.snapshot
WHERE iasj.snapshot = toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美东' area,'10000001' area_id,'CG美东' warehouse_name,
'' g_name,'' overseas_warehouse_code,'17' warehouse_id,dcwssi.shipping_sku shipped_sku,cg_east_usa sellable,
toInt32('0') not_for_sale,toInt32('0') total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,dcwssi.snapshot,'dws_cg_warehouse_shipping_sku_inventory_jdy&In_transit_tracking_jdy'
from rs_dw.dws_cg_warehouse_shipping_sku_inventory_jdy dcwssi
LEFT JOIN (
SELECT sku,snapshot,SUM(CASE WHEN status = '未上架' AND warehouse in ('MD - Aberdeen WH35','NJ - Cranbury Large Parcel WH23','NJ - Cranbury Small Parcel WH13') THEN number_of_pieces ELSE 0 END) AS In_maritime_shipping,
SUM(CASE WHEN status = '到仓未上架' AND warehouse in ('MD - Aberdeen WH35','NJ - Cranbury Large Parcel WH23','NJ - Cranbury Small Parcel WH13') THEN number_of_pieces ELSE 0 END) AS arrived_at_warehouse_but_not_shelved,
SUM(CASE WHEN status IN ('到仓未上架', '未上架') AND warehouse in ('MD - Aberdeen WH35','NJ - Cranbury Large Parcel WH23','NJ - Cranbury Small Parcel WH13') THEN number_of_pieces ELSE 0 END) AS total_in_transit
FROM rs_ods.In_transit_tracking_jdy
GROUP BY sku, snapshot) ittsj_agg
ON dcwssi.shipping_sku = ittsj_agg.sku AND dcwssi.snapshot = ittsj_agg.snapshot
where dcwssi.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美南' area,'10000003' area_id,'HYTX美南萨瓦纳仓-015仓' warehouse_name,
'互易仓:互易15号仓' g_name,'HYTX15' overseas_warehouse_code,'99' warehouse_id,iasj.sku shipped_sku,toInt32(if(empty(hytx15),'0',hytx15)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(hytx15),'0',hytx15)) total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美南' area,'10000003' area_id,'HYTX美南萨瓦纳仓-20C仓' warehouse_name,
'互易仓:互易20C仓' g_name,'HYTX20-C' overseas_warehouse_code,'104' warehouse_id,iasj.sku shipped_sku,toInt32(if(empty(hytx20_c),'0',hytx20_c)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(hytx20_c),'0',hytx20_c)) total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美南' area,'10000003' area_id,'美东南POL1(OPEN-E仓）' warehouse_name,
'开仓了:POL1' g_name,'POL1' overseas_warehouse_code,'0' warehouse_id,iasj.sku shipped_sku,toInt32('0') sellable,
toInt32('0') not_for_sale,toInt32('0') total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美南' area,'10000003' area_id,'美东南POL3(OPEN-E仓）' warehouse_name,
'开仓了:POL3' g_name,'POL3' overseas_warehouse_code,'93' warehouse_id,iasj.sku shipped_sku,toInt32(if(empty(pol3),'0',pol3)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(pol3),'0',pol3)) total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT '美国' AS country,'美南' AS area,'10000003' AS area_id,'美南SAV自营仓' AS warehouse_name,'互易-孟菲斯:sav自营仓' AS g_name,'GA-1' AS overseas_warehouse_code,
'107' AS warehouse_id,iasj.sku AS shipped_sku,toInt32(if(empty(iasj.ga1),'0',iasj.ga1)) AS sellable,toInt32('0') AS not_for_sale,
toInt32(if(empty(iasj.ga1),'0',iasj.ga1)) AS total_in_warehouse,toInt32(ittsj_agg.In_maritime_shipping) AS In_maritime_shipping,
toInt32('0') AS secondary_transfer,toInt32(ittsj_agg.arrived_at_warehouse_but_not_shelved) AS arrived_at_warehouse_but_not_shelved,
toInt32(ittsj_agg.total_in_transit) AS total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy&In_transit_tracking_jdy'
FROM rs_ods.inventory_america_statistics_jdy iasj
LEFT JOIN (
SELECT sku,snapshot,SUM(CASE WHEN status = '未上架' AND warehouse = 'GA-1' THEN number_of_pieces ELSE 0 END) AS In_maritime_shipping,
SUM(CASE WHEN status = '到仓未上架' AND warehouse = 'GA-1' THEN number_of_pieces ELSE 0 END) AS arrived_at_warehouse_but_not_shelved,
SUM(CASE WHEN status IN ('到仓未上架', '未上架') AND warehouse = 'GA-1' THEN number_of_pieces ELSE 0 END) AS total_in_transit
FROM rs_ods.In_transit_tracking_jdy
GROUP BY sku, snapshot) ittsj_agg
ON iasj.sku = ittsj_agg.sku AND iasj.snapshot = ittsj_agg.snapshot
WHERE iasj.snapshot = toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美南' area,'10000003' area_id,'CG美南' warehouse_name,
'' g_name,'' overseas_warehouse_code,'37' warehouse_id,dcwssi.shipping_sku shipped_sku,cg_south_usa sellable,
toInt32('0') not_for_sale,toInt32('0') total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,dcwssi.snapshot,'dws_cg_warehouse_shipping_sku_inventory_jdy&In_transit_tracking_jdy'
from rs_dw.dws_cg_warehouse_shipping_sku_inventory_jdy dcwssi
LEFT JOIN (
SELECT sku,snapshot,SUM(CASE WHEN status = '未上架' AND warehouse in ('FL - Jacksonville WH28','GA - Port Wentworth (Savannah) WH25','GA - McDonough WH17') THEN number_of_pieces ELSE 0 END) AS In_maritime_shipping,
SUM(CASE WHEN status = '到仓未上架' AND warehouse in ('FL - Jacksonville WH28','GA - Port Wentworth (Savannah) WH25','GA - McDonough WH17') THEN number_of_pieces ELSE 0 END) AS arrived_at_warehouse_but_not_shelved,
SUM(CASE WHEN status IN ('到仓未上架', '未上架') AND warehouse in ('FL - Jacksonville WH28','GA - Port Wentworth (Savannah) WH25','GA - McDonough WH17') THEN number_of_pieces ELSE 0 END) AS total_in_transit
FROM rs_ods.In_transit_tracking_jdy
GROUP BY sku, snapshot) ittsj_agg
ON dcwssi.shipping_sku = ittsj_agg.sku AND dcwssi.snapshot = ittsj_agg.snapshot
where dcwssi.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT '美国' AS country,'美西' AS area,'10000002' AS area_id,'HYTX美西洛杉矶仓-003仓' AS warehouse_name,'互易仓:互易3号仓' AS g_name,'CA-1375' AS overseas_warehouse_code,
'97' AS warehouse_id,iasj.sku AS shipped_sku,toInt32(if(empty(iasj.ca_1375),'0',iasj.ca_1375)) AS sellable,toInt32('0') AS not_for_sale,
toInt32(if(empty(iasj.ca_1375),'0',iasj.ca_1375)) AS total_in_warehouse,toInt32(ittsj_agg.In_maritime_shipping) AS In_maritime_shipping,
toInt32('0') AS secondary_transfer,toInt32(ittsj_agg.arrived_at_warehouse_but_not_shelved) AS arrived_at_warehouse_but_not_shelved,
toInt32(ittsj_agg.total_in_transit) AS total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy&In_transit_tracking_jdy'
FROM rs_ods.inventory_america_statistics_jdy iasj
LEFT JOIN (
SELECT sku,snapshot,SUM(CASE WHEN status = '未上架' AND warehouse = 'CA-1375' THEN number_of_pieces ELSE 0 END) AS In_maritime_shipping,
SUM(CASE WHEN status = '到仓未上架' AND warehouse = 'CA-1375' THEN number_of_pieces ELSE 0 END) AS arrived_at_warehouse_but_not_shelved,
SUM(CASE WHEN status IN ('到仓未上架', '未上架') AND warehouse = 'CA-1375' THEN number_of_pieces ELSE 0 END) AS total_in_transit
FROM rs_ods.In_transit_tracking_jdy
GROUP BY sku, snapshot) ittsj_agg
ON iasj.sku = ittsj_agg.sku AND iasj.snapshot = ittsj_agg.snapshot
WHERE iasj.snapshot = toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美西' area,'10000002' area_id,'HYTX美西洛杉矶仓-017B仓' warehouse_name,
'互易仓:互易17B号仓' g_name,'HYTX17B' overseas_warehouse_code,'101' warehouse_id,iasj.sku shipped_sku,toInt32(if(empty(hytx17b),'0',hytx17b)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(hytx17b),'0',hytx17b)) total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美西' area,'10000002' area_id,'HYTX美西洛杉矶仓-017仓' warehouse_name,
'互易仓:互易17仓' g_name,'HYTX17' overseas_warehouse_code,'100' warehouse_id,iasj.sku shipped_sku,toInt32(if(empty(hytx17),'0',hytx17)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(hytx17),'0',hytx17)) total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美西' area,'10000002' area_id,'HYTX美西洛杉矶仓-026仓' warehouse_name,
'互易仓:互易26仓' g_name,'HYTX26' overseas_warehouse_code,'204' warehouse_id,iasj.sku shipped_sku,toInt32('0') sellable,
toInt32('0') not_for_sale,toInt32('0') total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT '美国' AS country,'美西' AS area,'10000002' AS area_id,'美西-ALLA1仓' AS warehouse_name,'互易-孟菲斯:ALLA1' AS g_name,'ALLA1' AS overseas_warehouse_code,
'209' AS warehouse_id,iasj.sku AS shipped_sku,toInt32(if(empty(iasj.alla1 ),'0',iasj.alla1 )) AS sellable,toInt32('0') AS not_for_sale,
toInt32(if(empty(iasj.alla1 ),'0',iasj.alla1 )) AS total_in_warehouse,toInt32(ittsj_agg.In_maritime_shipping) AS In_maritime_shipping,
toInt32('0') AS secondary_transfer,toInt32(ittsj_agg.arrived_at_warehouse_but_not_shelved) AS arrived_at_warehouse_but_not_shelved,
toInt32(ittsj_agg.total_in_transit) AS total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy&In_transit_tracking_jdy'
FROM rs_ods.inventory_america_statistics_jdy iasj
LEFT JOIN (
SELECT sku,snapshot,SUM(CASE WHEN status = '未上架' AND warehouse = 'ALLA1' THEN number_of_pieces ELSE 0 END) AS In_maritime_shipping,
SUM(CASE WHEN status = '到仓未上架' AND warehouse = 'ALLA1' THEN number_of_pieces ELSE 0 END) AS arrived_at_warehouse_but_not_shelved,
SUM(CASE WHEN status IN ('到仓未上架', '未上架') AND warehouse = 'ALLA1' THEN number_of_pieces ELSE 0 END) AS total_in_transit
FROM rs_ods.In_transit_tracking_jdy
GROUP BY sku, snapshot) ittsj_agg
ON iasj.sku = ittsj_agg.sku AND iasj.snapshot = ittsj_agg.snapshot
WHERE iasj.snapshot = toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美西' area,'10000002' area_id,'美西JSN(OPEN-E仓）' warehouse_name,
'开仓了:JSN' g_name,'JSN' overseas_warehouse_code,'95' warehouse_id,iasj.sku shipped_sku,toInt32('0') sellable,
toInt32('0') not_for_sale,toInt32('0') total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美西' area,'10000002' area_id,'美西RIA(OPEN-E仓）' warehouse_name,
'开仓了:RIA' g_name,'RIA' overseas_warehouse_code,'96' warehouse_id,iasj.sku shipped_sku,toInt32(if(empty(ria),'0',ria)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(ria),'0',ria)) total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美西' area,'10000002' area_id,'HYTX美西LA仓-016仓' warehouse_name,
'' g_name,'' overseas_warehouse_code,'0' warehouse_id,iasj.sku shipped_sku,toInt32(if(empty(hytx_los_angeles_warehouse_wh_016_us_west),'0',hytx_los_angeles_warehouse_wh_016_us_west)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(hytx_los_angeles_warehouse_wh_016_us_west),'0',hytx_los_angeles_warehouse_wh_016_us_west)) total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美西' area,'10000002' area_id,'CG美南' warehouse_name,
'' g_name,'' overseas_warehouse_code,'27' warehouse_id,dcwssi.shipping_sku shipped_sku,cg_west_usa sellable,
toInt32('0') not_for_sale,toInt32('0') total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,dcwssi.snapshot,'dws_cg_warehouse_shipping_sku_inventory_jdy&In_transit_tracking_jdy'
from rs_dw.dws_cg_warehouse_shipping_sku_inventory_jdy dcwssi
LEFT JOIN (
SELECT sku,snapshot,SUM(CASE WHEN status = '未上架' AND warehouse in ('CA - Lathrop WH26','CA - Perris Small Parcel WH18','CA - Perris Large Parcel WH9') THEN number_of_pieces ELSE 0 END) AS In_maritime_shipping,
SUM(CASE WHEN status = '到仓未上架' AND warehouse in ('CA - Lathrop WH26','CA - Perris Small Parcel WH18','CA - Perris Large Parcel WH9') THEN number_of_pieces ELSE 0 END) AS arrived_at_warehouse_but_not_shelved,
SUM(CASE WHEN status IN ('到仓未上架', '未上架') AND warehouse in ('CA - Lathrop WH26','CA - Perris Small Parcel WH18','CA - Perris Large Parcel WH9') THEN number_of_pieces ELSE 0 END) AS total_in_transit
FROM rs_ods.In_transit_tracking_jdy
GROUP BY sku, snapshot) ittsj_agg
ON dcwssi.shipping_sku = ittsj_agg.sku AND dcwssi.snapshot = ittsj_agg.snapshot
where dcwssi.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT '美国' AS country,'美中' AS area,'10000004' AS area_id,'孟菲斯仓' AS warehouse_name,'互易-孟菲斯:4259孟菲斯' AS g_name,'Mem 1' AS overseas_warehouse_code,
'108' AS warehouse_id,iasj.sku AS shipped_sku,toInt32(if(empty(iasj.wh_4259_inventory),'0',iasj.wh_4259_inventory)) AS sellable,toInt32('0') AS not_for_sale,
toInt32(if(empty(iasj.wh_4259_inventory),'0',iasj.wh_4259_inventory)) AS total_in_warehouse,toInt32(ittsj_agg.In_maritime_shipping) AS In_maritime_shipping,
toInt32('0') AS secondary_transfer,toInt32(ittsj_agg.arrived_at_warehouse_but_not_shelved) AS arrived_at_warehouse_but_not_shelved,
toInt32(ittsj_agg.total_in_transit) AS total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy&In_transit_tracking_jdy'
FROM rs_ods.inventory_america_statistics_jdy iasj
LEFT JOIN (
SELECT sku,snapshot,SUM(CASE WHEN status = '未上架' AND warehouse = 'Mem 1' THEN number_of_pieces ELSE 0 END) AS In_maritime_shipping,
SUM(CASE WHEN status = '到仓未上架' AND warehouse = 'Mem 1' THEN number_of_pieces ELSE 0 END) AS arrived_at_warehouse_but_not_shelved,
SUM(CASE WHEN status IN ('到仓未上架', '未上架') AND warehouse = 'Mem 1' THEN number_of_pieces ELSE 0 END) AS total_in_transit
FROM rs_ods.In_transit_tracking_jdy
GROUP BY sku, snapshot) ittsj_agg
ON iasj.sku = ittsj_agg.sku AND iasj.snapshot = ittsj_agg.snapshot
WHERE iasj.snapshot = toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' AS country,'美中' AS area,'10000004' AS area_id,'孟菲斯仓-4148仓' warehouse_name,
'互易-孟菲斯:4148' g_name,'4148MEM' overseas_warehouse_code,'105' warehouse_id,iasj.sku shipped_sku,toInt32(if(empty(wh_4148_inventory),'0',wh_4148_inventory)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(wh_4148_inventory),'0',wh_4148_inventory)) total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,iasj.snapshot,'inventory_america_statistics_jdy'
from rs_ods.inventory_america_statistics_jdy iasj
where iasj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '美国' country,'美西' area,'10000002' area_id,'CG美中' warehouse_name,
'' g_name,'' overseas_warehouse_code,'47' warehouse_id,dcwssi.shipping_sku shipped_sku,cg_midwest_usa sellable,
toInt32('0') not_for_sale,toInt32('0') total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32('0') secondary_transfer,
toInt32('0') arrived_at_warehouse_but_not_shelved,toInt32('0') total_in_transit,dcwssi.snapshot,'dws_cg_warehouse_shipping_sku_inventory_jdy&In_transit_tracking_jdy'
from rs_dw.dws_cg_warehouse_shipping_sku_inventory_jdy dcwssi
LEFT JOIN (
SELECT sku,snapshot,SUM(CASE WHEN status = '未上架' AND warehouse in ('KY - Florence WH22','IL - Romeoville WH42','TX - Lancaster WH24','KY - Erlanger WH10') THEN number_of_pieces ELSE 0 END) AS In_maritime_shipping,
SUM(CASE WHEN status = '到仓未上架' AND warehouse in ('KY - Florence WH22','IL - Romeoville WH42','TX - Lancaster WH24','KY - Erlanger WH10')  THEN number_of_pieces ELSE 0 END) AS arrived_at_warehouse_but_not_shelved,
SUM(CASE WHEN status IN ('到仓未上架', '未上架') AND warehouse in ('KY - Florence WH22','IL - Romeoville WH42','TX - Lancaster WH24','KY - Erlanger WH10')  THEN number_of_pieces ELSE 0 END) AS total_in_transit
FROM rs_ods.In_transit_tracking_jdy
GROUP BY sku, snapshot) ittsj_agg
ON dcwssi.shipping_sku = ittsj_agg.sku AND dcwssi.snapshot = ittsj_agg.snapshot
where dcwssi.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '加拿大' AS country,'加西' AS area,'10000006' AS area_id,'加拿大-ATC-YVR1' warehouse_name,
'加拿大-ATC-YVR1' g_name,'ATC-YVR1' overseas_warehouse_code,'225' warehouse_id,sku shipped_sku,toInt32(if(empty(atc_yvr1_available_inventory),'0',atc_yvr1_available_inventory)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(atc_yvr1_available_inventory),'0',atc_yvr1_available_inventory)) total_in_warehouse, toInt32('0') In_maritime_shipping,toInt32(if(empty(atc_yvr1_secondary_transfer_inventory),'0',atc_yvr1_secondary_transfer_inventory)) secondary_transfer,
toInt32(if(empty(atc_yvr1_warehouse_not_listed ),'0',atc_yvr1_warehouse_not_listed)) arrived_at_warehouse_but_not_shelved,(toInt32(if(empty(atc_yvr1_warehouse_not_listed ),'0',atc_yvr1_warehouse_not_listed))+toInt32(if(empty(atc_yvr1_secondary_transfer_inventory ),'0',atc_yvr1_secondary_transfer_inventory))) total_in_transit,
icsj.snapshot,'inventory_canadian_statistics_jdy'
from rs_ods.inventory_canadian_statistics_jdy icsj
where icsj.snapshot=toDate(now() - INTERVAL 2 DAY)
union all
SELECT  '加拿大' AS country,'加东' AS area,'10000005' AS area_id,'加拿大-蒙特利尔仓' warehouse_name,
'加拿大-蒙特利尔仓' g_name,'ATC-YUL1' overseas_warehouse_code,'211' warehouse_id,sku shipped_sku,toInt32(if(empty(montreal_warehouse_available_inventory_sale),'0',montreal_warehouse_available_inventory_sale)) sellable,
toInt32('0') not_for_sale,toInt32(if(empty(montreal_warehouse_available_inventory_sale),'0',montreal_warehouse_available_inventory_sale)) total_in_warehouse, toInt32(if(empty(inventory_in_transit_by_sea_freight ),'0',inventory_in_transit_by_sea_freight)) In_maritime_shipping,toInt32(if(empty(montreal_warehouse_secondary_transfer_inventory),'0',montreal_warehouse_secondary_transfer_inventory)) secondary_transfer,
toInt32(if(empty(montreal_warehouse_not_listed_yet ),'0',montreal_warehouse_not_listed_yet)) arrived_at_warehouse_but_not_shelved,(toInt32(if(empty(inventory_in_transit_by_sea_freight ),'0',inventory_in_transit_by_sea_freight))+toInt32(if(empty(montreal_warehouse_not_listed_yet ),'0',montreal_warehouse_not_listed_yet))+toInt32(if(empty(inventory_in_transit_by_sea_freight ),'0',inventory_in_transit_by_sea_freight))) total_in_transit,
icsj.snapshot,'inventory_canadian_statistics_jdy'
from rs_ods.inventory_canadian_statistics_jdy icsj
where icsj.snapshot=toDate(now() - INTERVAL 2 DAY))

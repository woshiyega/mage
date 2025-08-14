-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
 order_code,
 source_code,
 payment_time,
 ofo.so_order_code so_order_code, 
 ofo.warehouse_id warehouse_id,
 ew.name warehouse_name,
 ofo.delivery_status delivery_status,
 ofo.fo_order_code fo_order_code,
 ofoli.logistics_channel_name logistics_channel_name,
 ofoli.logistics_name logistics_name,
 ofoli.tracking_no tracking_no,
 ofod.sku sku,
 ofod.amount amount,
 ofod.expected_quantity expected_quantity,
 ofod.unit_price unit_price,
 ofod.discount discount,
 ofod.shipping_amount shipping_amount,
 ofo.shipped_time shipped_time,
 ofo.address address,
 ofo.area area,
 ofo.street street,
 ofo.house_number house_number,
 ofo.city city,
 ofo.province province,
 ofo.receive_postal_code receive_postal_code,
 ofo.country country,
 ofo.receive_phone receive_phone,
 eodsm.delivery_status_name delivery_status_name
from e_rsjc.oms_so_order final 
left join (
    select so_order_code, warehouse_id, delivery_status, order_code fo_order_code,
     shipped_time, address, area, street, house_number, city, province, receive_postal_code, country, receive_phone
     from
    e_rsjc.oms_fo_order final where management_status != 'DELETE') ofo
    on ofo.so_order_code=order_code
left join (
    select order_code foli_order_code, logistics_channel_name, logistics_name, tracking_no from e_rsjc.oms_fo_order_logistics_info final
) ofoli on ofo.fo_order_code=ofoli.foli_order_code
left join (
    select order_code fod_order_code, sku, amount, expected_quantity, unit_price, shipping_amount, discount from e_rsjc.oms_fo_order_detail final
) ofod on ofod.fod_order_code=ofo.fo_order_code
left join (
    select id, name from e_rsjc.e_warehouse
) ew on ofo.warehouse_id=ew.id
left join (
    select delivery_status, delivery_status_name from rs_ods.e_oms_devliery_status_mapping final
) eodsm on ofo.delivery_status=eodsm.delivery_status
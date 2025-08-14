-- Docs: https://docs.mage.ai/guides/sql-blocks
INSERT INTO rs_dw.sale_msku_order_detail
SELECT
    concat('A-',toString(esoi.id)) AS id,

    'AMAZON' AS sale_platform,

    toString(eso.market_id) AS shop_id,

    emk.shop_name as g_shop_name,

    'Amazon' as platform_name,

    ocp.platform_manager as platform_owner,

    jds.shop_name as shop_name,

    ifNull(ocs.shop_manager,'') shop_owner,

    emk.site_name as site_name,

    order_id,

    '' as order_item_id,

    if(eso.business_order = 1 , 'B2B' , 'B2C') AS order_type,

    if(eso.ship_fulfillment = 'MFN', '自发货', '平台发货') as ship_channel,

    case eso.order_status 
    when 3 then '已发货'
    when 4 then '已取消'
    else '处理中'
    end as order_status,

    toString(eso.order_status) as order_status_code,

    toString(order_status) AS platform_status,

    toString(eso.order_status) as platform_status_code,

    esoi.seller_sku as msku,

    esoi.asin as asin,

    if(quantity_ordered=0,0,item_price/quantity_ordered) as selling_price,

    item_price,

    shipping_price,

    esoi.promotion_discount + esoi.shipping_discount as promotion_discount,

    if(quantity_ordered= 0, 0, net_sale / quantity_ordered) as per_item_price,

    item_price - promotion_discount + shipping_price as net_sale_bf,

    if(quantity_ordered = 0 or eso.order_status = 4, 0, item_price - promotion_discount + shipping_price) as net_sale,
 
    esoi.quantity_ordered AS quantity_ordered_bf,

    esoi.quantity_ordered AS quantity_ordered,

    purchase_date_utc + toIntervalHour(8) AS purchase_date,

    multiIf(eso.time_zone = 'US/Pacific', eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,'US/Pacific')),
    eso.time_zone = 'America/Mexico_City', eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,'America/Mexico_City')),
    eso.time_zone = 'America/Sao_Paulo', eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,'America/Sao_Paulo')),
    eso.time_zone = 'Europe/Berlin', eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,'Europe/Berlin')),
    eso.time_zone = 'Europe/London', eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,'Europe/London')),
    eso.time_zone = 'Europe/Madrid', eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,'Europe/Madrid')),
    eso.time_zone = 'Europe/Rome', eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,'Europe/Rome')),
    eso.time_zone = 'Europe/Paris', eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,'Europe/Paris')),
    eso.time_zone = 'Europe/Istanbul', eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,'Europe/Istanbul')),
    eso.time_zone = 'Europe/Amsterdam', eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,'Europe/Amsterdam')),
    eso.time_zone = 'Europe/Brussels', eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,'Europe/Brussels')),
    NULL) AS purchase_date_utc,

    eso.purchase_date AS purchase_date_market,

    toDateTime(substring(toString(toTimezone(purchase_date_utc,'US/Pacific')), 1, 19)) AS purchase_date_pst,

    ifNull(eso.currency_code, esoi.currency_code) AS currency_code,

    api.addressName AS receiver_name,
    api.addressPhone AS receiver_phone,
    eso.buyer_email AS buyer_account_email,
    eso.buyer_id AS buyer_id,
    api.addressPostalcode AS receive_postal_code,
    api.addressLine1 AS receiver_address_detail1,
    api.addressLine2 AS receiver_address_detail2,
    api.addressLine3 AS receiver_address_detail3,
    api.addressCity AS receiver_address_city,
    api.addressStateorregion AS receiver_address_state,
    api.addressCountrycode AS receiver_address_country,
    round(1.00/exg_rate,4) as exchange_rate,
    round(net_sale / exchange_rate,4) as net_sale_usd,
    '' as buyer_account_name,

    null as settlement_date,
    multiIf( 
        quantity_ordered = 0, 0, 
        tb.first_category_name = '庭院花园', multiIf( 
                    secondary_category_name in ('隧道暖房','工具房','种植物'), net_sale * 0.145,
                    secondary_category_name in ('户外桌椅','户外沙发'), if(per_item_price > 200, (per_item_price - 200)*0.1 + 200*0.15, per_item_price * 0.15 ) * quantity_ordered,
                    net_sale * 0.15),
        if(per_item_price > 200, (per_item_price - 200)*0.1 + 200*0.15, per_item_price * 0.15 ) * quantity_ordered
    ) as platform_fee,
    round(platform_fee / exchange_rate,4) as platform_fee_usd,
    null as refund_date,
    0 as refund_amount,
    0 as refund_amount_usd,

    eso.update_date AS update_time,
    eso.create_time AS create_time

FROM e_rsjc.e_sale_order AS eso final
LEFT JOIN (select * from api_gerpgo.e_sale_order final) api 
on eso.order_id = api.orderId
LEFT JOIN
(
    SELECT
        platform_status,

        platform_desc
    FROM rs_ods.e_amz_order_status_mapping
    FINAL
) AS eosm ON toString(eso.order_status) = eosm.platform_status
LEFT JOIN rs_dw.erp_shop_info  emk
ON eso.market_id = emk.shop_id
LEFT JOIN rs_dw.jdy_shop_name jds
on toString(eso.market_id) = jds.shop_id
-- left join rs_dw.manual_shop_mapping msm 
-- on splitByChar(':',emk.shop_name)[1] = msm.shop_name
LEFT JOIN
(
    SELECT DISTINCT
        management_status,
        tracking_no,
        shipped_time,
        source_code
    FROM rs_ods.oms_order_delivery_v FINAL
) ood ON ood.source_code = order_id
LEFT JOIN
(
    SELECT

        id,

        fid,

        currency_code,

        quantity_ordered,

        item_price,

        selling_price,

        shipping_discount,

        promotion_discount,

        shipping_price,

        seller_sku,

        asin

    FROM e_rsjc.e_sale_order_item AS esoi
    FINAL
) AS esoi 
ON esoi.fid = eso.id
left join (select platform_manager from api_jdy.oc_platform where platform='Amazon') as ocp 
on 1=1
left join api_jdy.oc_store as ocs
on shop_name = ocs.shop and platform_name = ocs.platform
LEFT JOIN (select msku, max(first_level_category_name)first_category_name, max(secondary_category_name)secondary_category_name 
           from rs_dw.e_products_mapping t where t.platform = 'Amazon' group by msku)tb
           on esoi.seller_sku = tb.msku  -- 关联msku,获取BID
left join rs_dw.dic_exchange_rate_to_usd excr 
on currency_code = excr.currency and substr(toString(purchase_date_pst),1,7) = excr.month_date
-- where toDate(update_time) >= date_sub(DAY, 1, today())

where id != 'A-0'
-- and toDate(update_time) >= date_sub(DAY, 1, today())

UNION ALL
-- Wayfair

select 
id
, sale_platform, shop_id, g_shop_name, platform, platform_owner, shop_name, shop_owner, site_name
, a.order_id as order_id
, order_item_id, order_type, ship_channel, order_status, order_status_code, platform_status, platform_status_code
, a.msku msku, asin 
, selling_price, item_price
, shipping_price
, promotion_discount
, per_item_price
, net_sale_bf, net_sale

, quantity_ordered_bf, quantity_ordered
, purchase_date, purchase_date_utc, purchase_date_market, purchase_date_pst
, currency_code, receiver_name ,receiver_phone ,buyer_account_email, buyer_id, receive_postal_code
, receiver_address_detail1, receiver_address_detail2, receiver_address_detail3
, receiver_address_city, receiver_address_state, receiver_address_country
, exchange_rate, net_sale_usd
, buyer_account_name
, b.settlement_date as settlement_date
, ifNull(if(net_sale = 0, 0, b.platform_fee * net_sale / sum(net_sale) over(partition by a.order_id)),0) as platform_fee
, platform_fee as platform_fee_usd
, c.refund_date as refund_date
, ifNull(if(net_sale = 0, 0, c.refund_amount * net_sale / sum(net_sale) over(partition by a.order_id, a.msku)),0) as refund_amount
, refund_amount as refund_amount_usd
, a.update_time update_time, a.create_time create_time
from 
(
   SELECT

    concat('M-',toString(oli.id)) AS id,

    -- oi.platform_id AS sales_channel,

    'WAYFAIR' as sale_platform,

    -- espm.sale_platform AS sale_platform,

    toString(oi.erp_shop_id) AS shop_id,

    emk.shop_name AS g_shop_name,

    'Wayfair' as platform,

    ocp.platform_manager as platform_owner,

    jds.shop_name as shop_name,

    ifNull(ocs.shop_manager,'') as shop_owner,

    case when substr(order_id,1,2) = 'CA' THEN 'CA' 
         when substr(order_id,1,2) = 'CS' then 'US' 
         else substr(order_id,1,2) end as site_name,

    oi.platform_order_id AS order_id,

    '' as order_item_id,

    'B2C' AS order_type,

    case when oi.order_performing_party=0  then '自发货'  
         when oi.order_performing_party=1  then '平台发货' 
         else '多渠道' end as ship_channel,

    if(oli.oms_order_status = 'CANCELLED', '已取消', '已成交') AS order_status,

    oli.oms_order_status as order_status_code,

    order_status as platform_status,

    order_status_code as platform_status_code,

    ifNull(oli.msku,'') AS msku,

    product_id as asin,

    ifNull(oli.product_unit_price,0) as selling_price,

    ifNull(oli.product_unit_price,0) * oli.buy_quantity AS item_price,

    0 AS shipping_price,

    0 AS promotion_discount,

    ifNull(oli.product_unit_price,0) as per_item_price,

    ifNull(oli.product_unit_price,0) * oli.buy_quantity as net_sale_bf,

    if(order_status='已取消', 0, ifNull(oli.product_unit_price,0) * oli.buy_quantity) AS net_sale,

    oli.buy_quantity AS quantity_ordered_bf,

    if(order_status='已取消', 0, oli.buy_quantity) AS quantity_ordered,

    oi.ordering_time + toIntervalHour(8) AS purchase_date,

    oi.ordering_time AS purchase_date_utc,

    oi.ordering_market_time AS purchase_date_market,

    toDateTime(substring(toString(toTimezone(oi.ordering_time,'US/Pacific')),1,19)) AS purchase_date_pst,

    oi.currency AS currency_code,

    oi.receiver_name AS receiver_name,
    oi.receiver_phone AS receiver_phone,
    oi.buyer_account_email AS buyer_account_email,
    oi.buyer_account_id AS buyer_id, 
    oi.receiver_address_post_code AS receive_postal_code,
    oi.receiver_address_detail1 AS receiver_address_detail1,
    oi.receiver_address_detail2 AS receiver_address_detail2,
    oi.receiver_address_detail3 AS receiver_address_detail3,
    oi.receiver_address_city AS receiver_address_city,
    oi.receiver_address_state AS receiver_address_state,
    -- oi.receiver_address_country_code AS receiver_address_country,

    case when substr(order_id,1,2) = 'CA' THEN 'CA' 
    when substr(order_id,1,2) = 'CS' then 'US' 
    else substr(order_id,1,2) end as receiver_address_country,

    round(1.00/exg_rate,4) as exchange_rate,
    round(net_sale / exchange_rate,4) as net_sale_usd,
    oi.buyer_account_name as buyer_account_name,
    oi.UPDATED_TIME AS `update_time`,
    oi.CREATED_TIME AS `create_time`

FROM e_multiplatform.order_info AS oi FINAL
LEFT JOIN ( select * from rs_ods.e_mp_order_status_mapping FINAL ) AS emosm
ON oi.platform_order_status = emosm.platform_status
LEFT JOIN
(
    SELECT
        id,

        order_id AS fid,

        msku,

        asin,

        product_id,

        buy_quantity,

        product_unit_price,

        product_discount_unit_price,

        refunded_total_amount,

        user_payment_amount,

        platform_commission,

        oms_order_status,

        tax,

        platform_order_line_id
    FROM e_multiplatform.order_line_info
    FINAL
) AS oli ON oi.id = oli.fid
LEFT JOIN rs_dw.erp_shop_info AS emk FINAL
ON oi.erp_shop_id = toString(emk.shop_id)
LEFT JOIN rs_dw.jdy_shop_name jds
on oi.erp_shop_id = jds.shop_id
-- left join rs_dw.manual_shop_mapping msm 
-- on splitByChar(':',emk.shop_name)[1] = msm.shop_name
left join rs_dw.dic_exchange_rate_to_usd excr 
on currency_code = excr.currency and  substr(toString(purchase_date_pst),1,7) = excr.month_date
left join (select platform_manager from api_jdy.oc_platform where platform='Wayfair') as ocp 
on 1=1
left join api_jdy.oc_store as ocs
on shop_name = ocs.shop and platform = ocs.platform
where oi.platform_id = 'WAYFAIR' and id != 'M-0' and id != 'M-'
-- and toDate(update_time) >= date_sub(DAY, 1, today()) 
) a 
left join rs_dw.wayfair_settlement_order b 
on a.order_id = b.order_id 
left join rs_dw.wayfair_refund_order c 
on a.order_id = c.order_id and a.msku = c.msku


UNION ALL
-- Walmart

SELECT

    concat('W-',toString(ool.id)) AS id,

    'WALMART' AS sale_platform,

    toString(oo.market_id) AS shop_id,

    emk.shop_name as g_shop_name,

    'Walmart' as platform,

    ocp.platform_manager as platform_owner,

    jds.shop_name as shop_name,

    ifNull(ocs.shop_manager,'') as shop_owner,

    if(ifNull(emk.site_name,'') = '', jds.site_code, emk.site_name) as site_name,

    oo.purchase_order_id AS order_id,

    '' as order_item_id,

    'B2C' as order_type,

    '自发货' as ship_channel,

    case ools.line_status 
         when 'Created' then '待发货'
         when 'Shipped' then '已发货'
         when 'Delivered' then '已送达'
         when 'Cancelled' then '已取消'
    end as order_status,

    ools.line_status as order_status_code,

    order_status as platform_status,

    order_status_code as platform_status_code,

    ool.item_msku AS msku,

    '' as asin,

    ool.charge_item_price as selling_price,

    ool.charge_item_price * ool.order_line_quantity AS item_price,

    ool.charge_shipping_price AS shipping_price,

    abs(ool.refund_total_price) AS promotion_discount,

    net_sale_bf / quantity_ordered_bf as per_item_price,

    item_price - promotion_discount + shipping_price AS net_sale_bf,

    if(order_status='已取消', 0, item_price - promotion_discount + shipping_price) AS net_sale,

    ool.order_line_quantity AS quantity_ordered_bf,

    if(order_status='已取消', 0, ool.order_line_quantity) AS quantity_ordered,

    oo.order_date_cst AS purchase_date,

    oo.order_date_cst - toIntervalHour(8) AS purchase_date_utc,

    oo.order_date AS purchase_date_market,

    toDateTime(substring(toString(toTimezone(purchase_date_utc,'US/Pacific')),1,19)) AS purchase_date_pst,

    oo.currency_code AS currency_code,

    oo.shipping_address_name AS receiver_name,
    oo.shipping_phone AS receiver_phone,
    oo.customer_email_id AS buyer_account_email,
    oo.buyer_id AS buyer_id,
    oo.shipping_address_postal_code AS receive_postal_code,
    oo.shipping_address_address1 AS receiver_address_detail1,
    oo.shipping_address_address2 AS receiver_address_detail2,
    NULL AS receiver_address_detail3,
    oo.shipping_address_city AS receiver_address_city,   
    oo.shipping_address_state AS receiver_address_state,
    if(oo.shipping_address_country='USA','US',oo.shipping_address_country) AS receiver_address_country,
    round(1.00/exg_rate,4) as exchange_rate,
    round(net_sale / exchange_rate,4) as net_sale_usd,
    '' as buyer_account_name,
    null as settlement_date,
    if( 
        quantity_ordered = 0, 0, 
        if(per_item_price > 200, (per_item_price - 200)*0.1 + 200*0.15, per_item_price * 0.15 ) * quantity_ordered
    ) as platform_fee,
    round(platform_fee / exchange_rate,4) as platform_fee_usd,
    null as refund_date,
    0 as refund_amount,
    0 as refund_amount_usd,
    oo.update_time AS update_time,
    oo.create_time AS create_time

FROM e_walmart.operation_order AS oo FINAL
LEFT JOIN
(
    SELECT
        status,
        platform_desc
    FROM rs_ods.e_order_status_mapping FINAL
    WHERE platform_code = 'WALMART'
) AS eosm ON oo.status_updated = eosm.status
LEFT JOIN rs_dw.erp_shop_info  emk
ON oo.market_id = emk.shop_id
-- left join rs_dw.manual_shop_mapping msm 
-- on splitByChar(':',emk.shop_name)[1] = msm.shop_name
left join rs_dw.jdy_shop_name jds
on toString(oo.market_id) = jds.shop_id
LEFT JOIN (select * from e_walmart.operation_order_line FINAL) AS ool
ON oo.id = ool.fid
LEFT JOIN (select * from e_walmart.operation_order_line_status FINAL) ools 
on ool.id = ools.fid
LEFT JOIN
(
    SELECT DISTINCT
        management_status,
        tracking_no,
        shipped_time,
        source_code
    FROM rs_ods.oms_order_delivery_v AS ood
    FINAL
) AS ood ON toString(ood.source_code) = oo.purchase_order_id
left join (select platform_manager from api_jdy.oc_platform where platform='Walmart') as ocp 
on 1=1
left join api_jdy.oc_store as ocs
on shop_name = ocs.shop and platform = ocs.platform
left join rs_dw.dic_exchange_rate_to_usd excr 
on currency_code = excr.currency and substr(toString(purchase_date_pst),1,7) = excr.month_date
where id != 'W-0' 
-- and toDate(oo.update_time) >= date_sub(DAY, 1, today())

UNION ALL 

-- 独立站

select 
id
, sale_platform, shop_id, g_shop_name, platform, platform_owner, shop_name, shop_owner, site_name
, order_id, order_item_id, order_type, ship_channel, order_status, order_status_code, platform_status, platform_status_code
, msku, asin 

, selling_price, item_price
, shipping_price
, promotion_discount
, per_item_price
, net_sale_bf, net_sale

, quantity_ordered_bf, quantity_ordered
, purchase_date, purchase_date_utc, purchase_date_market, purchase_date_pst
, currency_code, receiver_name ,receiver_phone ,buyer_account_email, buyer_id, receive_postal_code
, receiver_address_detail1, receiver_address_detail2, receiver_address_detail3
, receiver_address_city, receiver_address_state, receiver_address_country
, exchange_rate, net_sale_usd
, buyer_account_name
, null as settlement_date
, 0 as platform_fee
, 0 as platform_fee_usd
, null as refund_date
, 0 as refund_amount
, 0 as refund_amount_usd
, update_time, create_time
from
(
 SELECT

    concat('M-',toString(oli.id)) AS id,

    oi.platform_id AS sales_channel,

    espm.sale_platform AS sale_platform,

    oi.erp_shop_id AS shop_id,

    emk.shop_name AS g_shop_name,

    if(sale_platform='独立站', '独立站', upper(left(sale_platform, 1)) || lower(substring(sale_platform, 2))) as platform,

    ocp.platform_manager as platform_owner,

    jds.shop_name as shop_name,

    ifNull(ocs.shop_manager,'') shop_owner,

    if(ifNull(emk.site_name,'') = '', jds.site_code, emk.site_name) as site_name, 

    if(oi.platform_id IN ('SHOPIFY','SHOPLINE','TEAPPLIX'),oi.platform_order_number,oi.platform_order_id) AS order_id,

    if(platform='Temu',oli.platform_order_line_id,'') as order_item_id,

    'B2C' as order_type,

    '自发货' as ship_channel,

    case when oi.platform_order_status = 'restocked' then '已取消'
         when oi.platform_order_status = 'fulfilled' then '已发货'
         when oi.platform_order_status = 'null' then '待发货'
         else '已成交' end AS order_status,

    oi.platform_order_status as order_status_code,

    order_status as platform_status,

    order_status_code as platform_status_code,

    ifNull(oli.msku,'') AS msku,

    product_id as asin,

    -- emosm.platform_desc AS platform_status,

    oi.ordering_time + toIntervalHour(8) AS purchase_date,

    oi.ordering_time AS purchase_date_utc,

    oi.ordering_market_time AS purchase_date_market,

    toDateTime(substring(toString(toTimezone(oi.ordering_time,'US/Pacific')),1,19)) AS purchase_date_pst,

    if(order_status='已取消', 0, oli.buy_quantity) AS quantity_ordered,

    ifNull(oli.buy_quantity,0) AS quantity_ordered_bf,

    coalesce(toDecimal64(oli.product_unit_price,8),toDecimal64(0.,8)) as selling_price,

    selling_price * oli.buy_quantity as item_price,

    (((ifNull(oli.product_discount_unit_price, selling_price) * oli.buy_quantity) + shipping_price) - w_shipping_price_seller_discount) + platform_discount AS net_sale_bf,

    if(quantity_ordered_bf=0, 0, net_sale_bf / quantity_ordered_bf) as per_item_price,

    ((net_sale + oli.platform_commission) + tax) - refund AS net_sale_wo_refund,
    (user_pay + tax) - refund AS net_user_pay,
    ifNull(toDecimal64(ratio * toFloat64(oi.attribute7), 8), toDecimal64(0., 8)) AS shipping_price,
    (ifNull(toDecimal64(oi.attribute7, 8), toDecimal64(0., 8)) - ifNull(oi.buyer_pay_ship_fee, toDecimal64(0., 8))) - ifNull(toDecimal64(esout.shipping_fee_seller_discount, 8), toDecimal64(0., 8)) AS shipping_price_platform_discount,
    (ifNull(toDecimal64(oi.attribute7, 8), toDecimal64(0., 8)) - ifNull(oi.buyer_pay_ship_fee, toDecimal64(0., 8))) - ifNull(toDecimal64(esout.shipping_fee_platform_discount, 8), toDecimal64(0., 8)) AS shipping_price_seller_discount,
    toDecimal64(shipping_price_seller_discount * ratio, 8) AS w_shipping_price_seller_discount,
    toDecimal64(ifNull(oi.platform_discount * ratio, 0.), 8) AS platform_discount,
    oli.refunded_total_amount AS refund,
    oli.user_payment_amount AS user_pay,
    oli.tax AS tax,
    oi.discount_fee,
    if((quantity_ordered > 0) AND (oi.buy_total_count > 0), quantity_ordered / oi.buy_total_count, 1.) AS ratio,
    toDecimal64(if(oli.product_discount_unit_price IS NULL, if(oi.discount_fee > 0, oi.discount_fee, 0), (item_price - net_sale_bf) + shipping_price), 8) AS promotion_discount,

    if(order_status = '已取消', 0, net_sale_bf) as net_sale, 

    oi.currency AS currency_code,

    oi.receiver_name AS receiver_name,
    coalesce(oi.receiver_phone,oi.receiver_mobile_phone) AS receiver_phone,
    coalesce(oi.buyer_account_email) AS buyer_account_email,
    oi.buyer_account_name AS buyer_account_name,
    oi.buyer_account_id AS buyer_id,
    coalesce(oi.receiver_address_post_code) AS receive_postal_code,
    coalesce(oi.receiver_address_detail1) AS receiver_address_detail1,
    coalesce(oi.receiver_address_detail2) AS receiver_address_detail2,
    coalesce(oi.receiver_address_detail3) AS receiver_address_detail3,
    coalesce(oi.receiver_address_city) AS receiver_address_city,
    coalesce(oi.receiver_address_state) AS receiver_address_state,
    oi.receiver_address_country_code AS receiver_address_country,
    round(1.00/exg_rate,4) as exchange_rate,
    round(net_sale / exchange_rate,4) as net_sale_usd,
    oi.UPDATED_TIME AS `update_time`,
    oi.CREATED_TIME AS `create_time`

FROM e_multiplatform.order_info AS oi
FINAL
LEFT JOIN ( select * from rs_ods.e_mp_order_status_mapping FINAL )AS emosm
 ON oi.platform_order_status = emosm.platform_status
LEFT JOIN
(
    SELECT
        id,

        order_id AS fid,

        msku,

        product_id,

        asin,

        buy_quantity,

        product_unit_price,

        product_discount_unit_price,

        refunded_total_amount,

        user_payment_amount,

        platform_commission,

        tax,

        platform_order_line_id
    FROM e_multiplatform.order_line_info
    FINAL
) AS oli ON oi.id = oli.fid
LEFT JOIN
(
    SELECT
        order_id AS order_id_tk,

        msku,

        shipping_fee_seller_discount,

        shipping_fee_platform_discount
    FROM rs_dw.e_sale_order_upload_tiktok
    FINAL
) AS esout ON (oi.platform_order_id = esout.order_id_tk) AND (oli.msku = esout.msku)
LEFT JOIN rs_dw.erp_shop_info AS emk FINAL ON oi.erp_shop_id = toString(emk.shop_id)
-- LEFT JOIN rs_dw.manual_shop_mapping msm 
-- on splitByChar(':',emk.shop_name)[1] = msm.shop_name
LEFT JOIN rs_dw.jdy_shop_name jds 
on oi.erp_shop_id = jds.shop_id
LEFT JOIN rs_dw.e_sale_platform_mapping AS espm FINAL 
ON oi.platform_id = espm.sale_channel
-- left join rs_ods.temu_sale_order_detail tma 
-- on oli.platform_order_line_id = tma.order_sn
-- left join rs_ods.temu_order_shipping_info tms 
-- on order_id = tms.parent_order_sn
left join rs_dw.dic_exchange_rate_to_usd excr 
on currency_code = excr.currency and  substr(toString(purchase_date_pst),1,7) = excr.month_date
left join api_jdy.oc_platform as ocp 
on if(sale_platform='独立站', '独立站', upper(left(sale_platform, 1)) || lower(substring(sale_platform, 2))) = ocp.platform
left join api_jdy.oc_store as ocs
on shop_name = ocs.shop and platform = ocs.platform

-- where toDate(update_date) >= date_sub(DAY, 1, today())
where platform not in ('Wayfair','Shein','Temu','Tiktok') and id != 'M-'
-- and toDate(oi.UPDATED_TIME) >= date_sub(DAY, 1, today())
)

UNION ALL 

-- Shein

select id, sale_platform, shop_id, g_shop_name, platform, platform_owner, shop_name, shop_owner, site_name
, order_id, order_item_id, order_type, ship_channel, order_status, order_status_code, platform_status, platform_status_code
, msku, asin 
, selling_price, item_price, shipping_price, promotion_discount, per_item_price
, net_sale_bf, net_sale, quantity_ordered_bf, quantity_ordered
, purchase_date, purchase_date_utc, purchase_date_market, purchase_date_pst
, currency_code, receiver_name ,receiver_phone ,buyer_account_email, buyer_id, receive_postal_code
, receiver_address_detail1, receiver_address_detail2, receiver_address_detail3
, receiver_address_city, receiver_address_state, receiver_address_country
, exchange_rate, net_sale_usd
, '' as buyer_account_name
, null as settlement_date
, 0 as platform_fee
, 0 as platform_fee_usd
, null as refund_date
, 0 as refund_amount
, 0 as refund_amount_usd
, update_time, create_time
from
(
 SELECT

    concat('M-',toString(oli.id)) AS id,

    oi.platform_id AS sales_channel,

    espm.sale_platform AS sale_platform,

    oi.erp_shop_id AS shop_id,

    emk.shop_name AS g_shop_name,

    upper(left(sale_platform, 1)) || lower(substring(sale_platform, 2)) as platform,

    ocp.platform_manager as platform_owner,

    jds.shop_name as shop_name,

    ifNull(ocs.shop_manager,'') shop_owner,

    if(ifNull(emk.site_name,'') = '', jds.site_code, emk.site_name) as site_name, 

    oi.platform_order_id AS order_id,

    '' as order_item_id,

    'B2C' as order_type,

    '自发货' as ship_channel,

     case 
          when oli.oms_order_status = 'CANCELLED' then '已取消' -- 部分取消
          when oi.platform_order_status = 'refund' then '已取消'
          when oi.platform_order_status = 'Shipped' then '已发货'
          when oi.platform_order_status = 'Received' then '已签收'
          when oi.platform_order_status = 'To Be Shipped' then '待发货'
          when oi.platform_order_status = 'To be collected by SHEIN' then '待揽收'
          else '已签收' end AS order_status,

    oi.platform_order_status as order_status_code,

    order_status as platform_status,

    order_status_code as platform_status_code,

    ifNull(oli.msku,'') AS msku,

    product_id as asin,

    -- emosm.platform_desc AS platform_status,

    oi.order_allocate_time + toIntervalHour(8) AS purchase_date,

    oi.order_allocate_time AS purchase_date_utc,

    oi.order_allocate_market_time AS purchase_date_market,

    toDateTime(substring(toString(toTimezone(oi.order_allocate_time,'US/Pacific')),1,19)) AS purchase_date_pst,

    if(order_status='已取消', 0, oli.buy_quantity) AS quantity_ordered,

    ifNull(oli.buy_quantity,0) AS quantity_ordered_bf,

    oli.user_payment_amount - oli.transaction_fee as net_sale_bf,

    if(order_status = '已取消', 0, net_sale_bf) as net_sale, 

    null as selling_price,

    null as item_price, --商品总价

    if(quantity_ordered_bf = 0, 0, net_sale_bf / quantity_ordered_bf) as per_item_price, --销售单价

    null AS shipping_price,

    null as promotion_discount,

    oi.currency AS currency_code,

    coalesce(oi.buyer_account_name,oi.receiver_name) AS receiver_name,
    coalesce(oi.receiver_phone,oi.receiver_mobile_phone) AS receiver_phone,
    coalesce(oi.buyer_account_email) AS buyer_account_email,
    oi.buyer_account_id AS buyer_id,
    oi.receiver_address_post_code AS receive_postal_code,
    oi.receiver_address_detail1 AS receiver_address_detail1,
    oi.receiver_address_detail2 AS receiver_address_detail2,
    oi.receiver_address_detail3 AS receiver_address_detail3,
    oi.receiver_address_city AS receiver_address_city,
    oi.receiver_address_state AS receiver_address_state,
    oi.receiver_address_country_code AS receiver_address_country,
    round(1.00/exg_rate,4) as exchange_rate,
    round(net_sale / exchange_rate,4) as net_sale_usd,
    oi.UPDATED_TIME AS `update_time`,
    oi.CREATED_TIME AS `create_time`

FROM e_multiplatform.order_info AS oi
FINAL
LEFT JOIN ( select * from rs_ods.e_mp_order_status_mapping FINAL )AS emosm
 ON oi.platform_order_status = emosm.platform_status
LEFT JOIN
(
    SELECT
        id,

        order_id AS fid,

        msku,

        product_id,

        asin,

        buy_quantity,

        product_unit_price,

        product_discount_unit_price,

        refunded_total_amount,

        user_payment_amount,

        platform_commission,

        transaction_fee,

        tax,

        platform_order_line_id,

        oms_order_status

    FROM e_multiplatform.order_line_info
    FINAL
) AS oli ON oi.id = oli.fid
LEFT JOIN
(
    SELECT
        order_id AS order_id_tk,

        msku,

        shipping_fee_seller_discount,

        shipping_fee_platform_discount
    FROM rs_dw.e_sale_order_upload_tiktok
    FINAL
) AS esout ON (oi.platform_order_id = esout.order_id_tk) AND (oli.msku = esout.msku)
LEFT JOIN rs_dw.erp_shop_info AS emk FINAL ON oi.erp_shop_id = toString(emk.shop_id)
-- LEFT JOIN rs_dw.manual_shop_mapping msm 
-- on splitByChar(':',emk.shop_name)[1] = msm.shop_name
LEFT JOIN rs_dw.jdy_shop_name jds 
on oi.erp_shop_id = jds.shop_id
LEFT JOIN rs_dw.e_sale_platform_mapping AS espm FINAL 
ON oi.platform_id = espm.sale_channel
left join rs_dw.dic_exchange_rate_to_usd excr 
on currency_code = excr.currency and  substr(toString(purchase_date_pst),1,7) = excr.month_date
left join api_jdy.oc_platform as ocp 
on upper(left(sale_platform, 1)) || lower(substring(sale_platform, 2)) = ocp.platform
left join api_jdy.oc_store as ocs
on shop_name = ocs.shop and platform = ocs.platform

-- where toDate(update_date) >= date_sub(DAY, 1, today())
where platform_id in ('SHEIN','SHEIN_POP_MANAGED') and id != 'M-0' and id != 'M-'
-- and toDate(oi.UPDATED_TIME) >= date_sub(DAY, 1, today()) 
)

UNION ALL 

-- TEMU

select 
id
, sale_platform, shop_id, g_shop_name, platform, platform_owner, shop_name, shop_owner, site_name
, order_id, order_item_id, order_type, ship_channel, order_status, order_status_code, platform_status, platform_status_code
, msku, asin 

, selling_price, item_price
, shipping_price
, promotion_discount
, per_item_price
, net_sale_bf, net_sale

, quantity_ordered_bf, quantity_ordered
, purchase_date, purchase_date_utc, purchase_date_market, purchase_date_pst
, currency_code, receiver_name ,receiver_phone ,buyer_account_email, buyer_id, receive_postal_code
, receiver_address_detail1, receiver_address_detail2, receiver_address_detail3
, receiver_address_city, receiver_address_state, receiver_address_country
, exchange_rate, net_sale_usd
, buyer_account_name
, null as settlement_date
, 0 as platform_fee
, 0 as platform_fee_usd
, null as refund_date
, 0 as refund_amount
, 0 as refund_amount_usd
, update_time, create_time
from
(
 SELECT

    concat('M-',toString(oli.id)) AS id,

    oi.platform_id AS sales_channel,

    espm.sale_platform AS sale_platform,

    oi.erp_shop_id AS shop_id,

    emk.shop_name AS g_shop_name,

    upper(left(sale_platform, 1)) || lower(substring(sale_platform, 2)) as platform,

    ocp.platform_manager as platform_owner,

    jds.shop_name as shop_name,

    ifNull(ocs.shop_manager,'') shop_owner,

    if(ifNull(emk.site_name,'') = '', jds.site_code, emk.site_name) as site_name, 

    oi.platform_order_id AS order_id,

    oli.platform_order_line_id as order_item_id,

    'B2C' as order_type,

    '自发货' as ship_channel,

    if( tma.order_sn = '' , case oli.platform_order_line_status  
          when '5' then '已签收'
          when '4' then '已发货'
          when '3' then '已取消'
          when '2' then '待发货'
          else '处理中' end, if(tma.order_status = '挂起中','处理中',tma.order_status) ) AS order_status,

    oi.platform_order_status as order_status_code,

    order_status as platform_status,

    order_status_code as platform_status_code,

    if(tma.order_sn = '', oli.msku, tma.sku_code) AS msku,

    if( toString(tma.item_id) = '0', product_id, toString(tma.item_id)) as asin,

    oi.ordering_time + toIntervalHour(8) AS purchase_date,

    oi.ordering_time AS purchase_date_utc,

    oi.ordering_market_time AS purchase_date_market,

    -- toDateTime(substring(toString(  if(tma.parent_order_time_pt ='1970-01-01 00:00:00', toTimezone(oi.ordering_time,'US/Pacific') ,tma.parent_order_time_pt )),1,19)) AS purchase_date_pst,
    
    if(tma.parent_order_time_pt='1970-01-01 00:00:00',  toDateTime(substring(toString(toTimezone(oi.ordering_time,'US/Pacific')),1,19)), tma.parent_order_time_pt) as purchase_date_pst,

    if(tma.order_sn = '', if( order_status = '已取消', 0, oli.buy_quantity), tma.quantity) AS quantity_ordered,

    if(tma.order_sn = '',oli.buy_quantity, tma.original_order_quantity)  AS quantity_ordered_bf,

    coalesce(toDecimal64(tma.unit_base_price_amount,8) ,toDecimal64(oli.product_unit_price,8), toDecimal64(0.,8)) as selling_price,

    selling_price * quantity_ordered_bf as item_price,

    if(selling_price = 0, ifNull(oli.product_discount_unit_price,0), selling_price)  * quantity_ordered_bf AS net_sale_bf,

    if(selling_price = 0, ifNull(oli.product_discount_unit_price,0), selling_price)  * quantity_ordered AS net_sale,

    if(quantity_ordered_bf=0, 0, net_sale_bf / quantity_ordered_bf) as per_item_price,

    (user_pay + tax) - refund AS net_user_pay,

    0 as shipping_price,
    (ifNull(toDecimal64(oi.attribute7, 8), toDecimal64(0., 8)) - ifNull(oi.buyer_pay_ship_fee, toDecimal64(0., 8))) - ifNull(toDecimal64(esout.shipping_fee_seller_discount, 8), toDecimal64(0., 8)) AS shipping_price_platform_discount,
    (ifNull(toDecimal64(oi.attribute7, 8), toDecimal64(0., 8)) - ifNull(oi.buyer_pay_ship_fee, toDecimal64(0., 8))) - ifNull(toDecimal64(esout.shipping_fee_platform_discount, 8), toDecimal64(0., 8)) AS shipping_price_seller_discount,
    toDecimal64(shipping_price_seller_discount * ratio, 8) AS w_shipping_price_seller_discount,
    toDecimal64(ifNull(oi.platform_discount * ratio, 0.), 8) AS platform_discount,
    
    oli.refunded_total_amount AS refund,
    oli.user_payment_amount AS user_pay,
    oli.tax AS tax,
    oi.discount_fee,

    if((quantity_ordered > 0) AND (oi.buy_total_count > 0), quantity_ordered / oi.buy_total_count, 1.) AS ratio,

    0 as promotion_discount,
    ifNull(oi.currency,tma.currency) AS currency_code,

    coalesce(if(tma.receipt_name='',null,tma.receipt_name),oi.buyer_account_name,oi.receiver_name) AS receiver_name,
    coalesce(if(tma.mobile='',null,tma.mobile),oi.receiver_phone,oi.receiver_mobile_phone) AS receiver_phone,
    coalesce(if(tma.mail='',null,tma.mail),oi.buyer_account_email) AS buyer_account_email,
    oi.buyer_account_id AS buyer_id,
    oi.buyer_account_name AS buyer_account_name,
    coalesce(if(tma.post_code='',null,tma.post_code),oi.receiver_address_post_code) AS receive_postal_code,
    coalesce(if(tma.address_line1='',null,tma.address_line1),oi.receiver_address_detail1) AS receiver_address_detail1,
    coalesce(if(tma.address_line2='',null,tma.address_line2),oi.receiver_address_detail2) AS receiver_address_detail2,
    coalesce(if(tma.address_line3='',null,tma.address_line3),oi.receiver_address_detail3) AS receiver_address_detail3,
    coalesce(if(tma.city='',null,tma.city),oi.receiver_address_city) AS receiver_address_city,
    coalesce(if(tma.state='',null,tma.state),oi.receiver_address_state) AS receiver_address_state,
    if(tma.country='', oi.receiver_address_country_code,tma.country) AS receiver_address_country,
    round(1.00/exg_rate,4) as exchange_rate,
    round(net_sale / exchange_rate,4) as net_sale_usd,
    oi.UPDATED_TIME AS `update_time`,
    oi.CREATED_TIME AS `create_time`

FROM e_multiplatform.order_info AS oi FINAL
LEFT JOIN ( select * from rs_ods.e_mp_order_status_mapping FINAL )AS emosm
 ON oi.platform_order_status = emosm.platform_status
LEFT JOIN
(
    SELECT
        id,

        order_id AS fid,

        msku,

        product_id,

        asin,

        buy_quantity,

        product_unit_price,

        product_discount_unit_price,

        refunded_total_amount,

        user_payment_amount,

        platform_commission,

        tax,

        platform_order_line_id,

        platform_order_line_status

    FROM e_multiplatform.order_line_info
    FINAL
) AS oli ON oi.id = oli.fid
LEFT JOIN
(
    SELECT
        order_id AS order_id_tk,

        msku,

        shipping_fee_seller_discount,

        shipping_fee_platform_discount
    FROM rs_dw.e_sale_order_upload_tiktok
    FINAL
) AS esout ON (oi.platform_order_id = esout.order_id_tk) AND (oli.msku = esout.msku)
LEFT JOIN rs_dw.erp_shop_info AS emk FINAL ON oi.erp_shop_id = toString(emk.shop_id)
-- LEFT JOIN rs_dw.manual_shop_mapping msm 
-- on splitByChar(':',emk.shop_name)[1] = msm.shop_name
LEFT JOIN rs_dw.jdy_shop_name jds 
on oi.erp_shop_id = jds.shop_id
LEFT JOIN rs_dw.e_sale_platform_mapping AS espm FINAL 
ON oi.platform_id = espm.sale_channel
left join rs_ods.temu_sale_order_detail tma 
on oli.platform_order_line_id = tma.order_sn
left join rs_ods.temu_order_shipping_info tms 
on order_id = tms.parent_order_sn
left join rs_dw.dic_exchange_rate_to_usd excr 
on currency_code = excr.currency and  substr(toString(purchase_date_pst),1,7) = excr.month_date
left join api_jdy.oc_platform as ocp 
on (upper(left(sale_platform, 1)) || lower(substring(sale_platform, 2))) = ocp.platform
left join api_jdy.oc_store as ocs
on shop_name = ocs.shop and platform = ocs.platform

where platform = 'Temu' and id != 'M-0' and id != 'M-'
-- and (toDate(oi.UPDATED_TIME) >= date_sub(DAY, 1, today()) or date(tma.update_time) >= date_sub(DAY, 1, today()))
)

UNION ALL

-- Tiktok

SELECT 
id
, sale_platform, shop_id, g_shop_name, platform, platform_owner, shop_name, shop_owner, site_name
, order_id, order_item_id, order_type, ship_channel, order_status, order_status_code, platform_status, platform_status_code
, msku, asin 

, selling_price, item_price

, shipping_price

, promotion_discount
, per_item_price
, net_sale_bf, net_sale

, quantity_ordered_bf, quantity_ordered
, purchase_date, purchase_date_utc, purchase_date_market, purchase_date_pst
, currency_code, receiver_name ,receiver_phone ,buyer_account_email, buyer_id, receive_postal_code
, receiver_address_detail1, receiver_address_detail2, buyer_message as receiver_address_detail3
, receiver_address_city, receiver_address_state, receiver_address_country
, exchange_rate, net_sale_usd
, '' as buyer_account_name
, null as settlement_date
, 0 as platform_fee
, 0 as platform_fee_usd
, null as refund_date
, 0 as refund_amount
, 0 as refund_amount_usd
, update_time, create_time
FROM
(
 SELECT

    concat('M-',toString(oli.id)) AS id,

    oi.platform_id AS sales_channel,

    espm.sale_platform AS sale_platform,

    oi.erp_shop_id AS shop_id,

    emk.shop_name AS g_shop_name,

    upper(left(sale_platform, 1)) || lower(substring(sale_platform, 2)) as platform,

    ocp.platform_manager as platform_owner,

    jds.shop_name as shop_name,

    ifNull(ocs.shop_manager,'') shop_owner,

    emk.site_name as site_name, 

    oi.platform_order_id AS order_id,

    '' as order_item_id,

    'B2C' as order_type,

    '自发货' as ship_channel,

    case when oi.platform_order_status = 'CANCELLED' then '已取消'
         when oi.platform_order_status IN ('COMPLETED','DELIVERED') then '已签收'
         when oi.platform_order_status = 'IN_TRANSIT' then '已发货'
         when oi.platform_order_status IN ('UNPAID','AWAITING_SHIPMENT','AWAITING_COLLECTION') then '待发货'
         else '已签收' end as order_status,

    oi.platform_order_status as order_status_code,

    order_status as platform_status,

    order_status_code as platform_status_code,

    ifNull(oli.msku,'') AS msku,

    asin as asin,

    oi.ordering_time + toIntervalHour(8) AS purchase_date,

    oi.ordering_time AS purchase_date_utc,

    oi.ordering_market_time AS purchase_date_market,

    toDateTime(substring(toString(toTimezone(oi.ordering_time,'US/Pacific')),1,19)) AS purchase_date_pst,

    if(order_status='已取消', 0, oli.buy_quantity) AS quantity_ordered,

    ifNull(oli.buy_quantity,0) AS quantity_ordered_bf,

    oli.product_unit_price as selling_price,

    oli.buyer_pay_ship_fee as shipping_price,

    selling_price * oli.buy_quantity as item_price,

    oli.sku_seller_discount as promotion_discount,

    item_price + shipping_price - promotion_discount as net_sale_bf,

    if(quantity_ordered_bf=0, 0, net_sale_bf / quantity_ordered_bf) as per_item_price,

    if(order_status = '已取消', 0, net_sale_bf) as net_sale, 

    ifNull(oi.currency,tma.currency) AS currency_code,

    coalesce(oi.buyer_account_name,oi.receiver_name) AS receiver_name,
    coalesce(oi.receiver_phone,oi.receiver_mobile_phone) AS receiver_phone,
    coalesce(oi.buyer_account_email) AS buyer_account_email,
    oi.buyer_account_id AS buyer_id,
    coalesce(oi.receiver_address_post_code) AS receive_postal_code,
    coalesce(oi.receiver_address_detail1) AS receiver_address_detail1,
    coalesce(oi.receiver_address_detail2) AS receiver_address_detail2,
    coalesce(oi.receiver_address_detail3) AS receiver_address_detail3,
    oi.receiver_address_city AS receiver_address_city,
    oi.receiver_address_state AS receiver_address_state,
    oi.receiver_address_country_code AS receiver_address_country,
    round(1.00/exg_rate,4) as exchange_rate,
    round(net_sale / exchange_rate,4) as net_sale_usd,
    -- oi.buyer_message buyer_message,
    if( oi.buyer_message like '%派送备注%',
            trimBoth(
            replaceRegexpAll(
                 substring(oi.buyer_message, position(oi.buyer_message, '派送备注:') + length('派送备注:')),
                 '[\\p{Han}\\p{Hangul}\\p{Arabic}p{Cyrillic}]',
                 ''
           )
        
         ), '') as buyer_message,
    oi.UPDATED_TIME AS `update_time`,
    oi.CREATED_TIME AS `create_time`

FROM e_multiplatform.order_info AS oi
FINAL
LEFT JOIN ( select * from rs_ods.e_mp_order_status_mapping FINAL )AS emosm
 ON oi.platform_order_status = emosm.platform_status
LEFT JOIN
(
    SELECT
        id,

        order_id AS fid,

        msku,

        product_id,

        asin,

        buy_quantity,

        product_unit_price,

        product_discount_unit_price,

        refunded_total_amount,

        user_payment_amount,

        platform_commission,

        buyer_pay_ship_fee,

        tax,

        platform_order_line_id,

        ifNull(toDecimal64(attribute8,2),0) as sku_seller_discount

    FROM e_multiplatform.order_line_info
    FINAL
) AS oli ON oi.id = oli.fid
LEFT JOIN
(
    SELECT
        order_id AS order_id_tk,

        msku,

        shipping_fee_seller_discount,

        shipping_fee_platform_discount
    FROM rs_dw.e_sale_order_upload_tiktok
    FINAL
) AS esout ON (oi.platform_order_id = esout.order_id_tk) AND (oli.msku = esout.msku)
LEFT JOIN rs_dw.erp_shop_info AS emk FINAL ON oi.erp_shop_id = toString(emk.shop_id)
-- LEFT JOIN rs_dw.manual_shop_mapping msm 
-- on splitByChar(':',emk.shop_name)[1] = msm.shop_name
LEFT JOIN rs_dw.jdy_shop_name jds 
on oi.erp_shop_id = jds.shop_id
LEFT JOIN rs_dw.e_sale_platform_mapping AS espm FINAL 
ON oi.platform_id = espm.sale_channel
left join rs_ods.temu_sale_order_detail tma 
on oli.platform_order_line_id = tma.order_sn
left join rs_ods.temu_order_shipping_info tms 
on order_id = tms.parent_order_sn
left join rs_dw.dic_exchange_rate_to_usd excr 
on currency_code = excr.currency and  substr(toString(purchase_date_pst),1,7) = excr.month_date
left join api_jdy.oc_platform as ocp 
on (upper(left(sale_platform, 1)) || lower(substring(sale_platform, 2))) = ocp.platform
left join api_jdy.oc_store as ocs
on shop_name = ocs.shop and platform = ocs.platform
where platform = 'Tiktok' and oi.platform_order_status != 'UNPAID' and id != 'M-'
--and toDate(oi.UPDATED_TIME) >= date_sub(DAY, 1, today())
)
;

optimize table rs_dw.manual_shop_mapping final;

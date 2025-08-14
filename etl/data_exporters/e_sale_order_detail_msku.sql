-- Docs: https://docs.mage.ai/guides/sql-blocks

select * from 
(
SELECT
    concat('A-',esoi.id) AS id,
    if(substring(sales_channel,1,6) = 'Amazon',
 'AMAZON',
 sales_channel) AS sales_channel,

    'AMAZON' AS sale_platform,

    toString(eso.market_id) AS shop_id,

    concat(concat(emk.alias,
 ':'),
 multiIf(eso.sales_channel = 'Amazon.com',
 'US',
 eso.sales_channel = 'Amazon.com.mx',
 'MX',
 eso.sales_channel = 'Amazon.ca',
 'CA',
 NULL)) AS shop_name,

    multiIf(eso.time_zone = 'US/Pacific',
 eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,
 'US/Pacific')),
 eso.time_zone = 'America/Mexico_City',
 eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,
 'America/Mexico_City')),
 eso.time_zone = 'America/Sao_Paulo',
 eso.purchase_date - toIntervalSecond(timeZoneOffset(eso.purchase_date,
 'America/Sao_Paulo')),
 NULL) AS purchase_date_utc,

    eso.purchase_date AS purchase_date_market,

 --    toDateTime(substring(toString(toTimezone(purchase_date_utc,
 -- 'US/Pacific')),
 -- 1,
 -- 19)) AS purchase_date_pst,

    order_id,

    eso.business_order AS business_order,

    eso.order_type AS order_type,

    multiIf(eso.order_status = 4,
 '已取消',
 eso.order_status = 0,
 '未付款',
 if(eso.ship_fulfillment = 'MFN',
 if(ood.management_status = '',
 '不发货',
 ood.management_status),
 eosme.status)) AS status,

    eosm.platform_desc AS platform_status,

    esoi.seller_sku AS msku,

    esoi.quantity_ordered AS quantity_ordered,

    ifNull(eso.currency_code,
 esoi.currency_code) AS currency_code,

    if(quantity_ordered > 0,
 esoi.item_price,
 0) AS item_price,

    if(quantity_ordered > 0,
 esoi.shipping_price,
 0) AS shipping_price,

    0 AS shipping_price_platform_discount,

    0 AS shipping_price_seller_discount,

    0 AS platform_discount,

    if(quantity_ordered > 0,
 esoi.promotion_discount + esoi.shipping_discount,
 0) AS promotion_discount,

    0 AS tax,

    eso.refund AS refund,

    eso.returns AS returns,

    if(eso.returns_date = 0, NULL, toDateTime(eso.returns_date/1000)) AS returns_date,

    ood.tracking_no AS tracking_no,

    ood.shipped_time AS shipped_time,

    eso.address_countrycode AS receiver_address_country,
    eso.address_stateorregion AS receiver_address_state,
    eso.address_city AS receiver_address_city,
    eso.address_line1 AS receiver_address_detail1,
    eso.address_line2 AS receiver_address_detail2,
    eso.address_line3 AS receiver_address_detail3,
    eso.address_postalcode AS receive_postal_code,
    eso.address_name AS receiver_name,
    eso.address_phone AS receiver_phone,
    eso.buyer_id AS buyer_id,
    eso.buyer_email      AS buyer_account_email,

    NULL AS remarks,
    eso.update_date AS update_date,
    eso.create_time AS create_date

FROM e_rsjc.e_sale_order AS eso
FINAL
LEFT JOIN
(
    SELECT
        platform_status,

        platform_desc
    FROM rs_ods.e_amz_order_status_mapping
    FINAL
) AS eosm ON toString(eso.order_status) = eosm.platform_status
LEFT JOIN (select * from e_rsjc.e_market final) AS emk
ON eso.market_id = emk.id
LEFT JOIN rs_ods.e_order_status_mapping_extra AS eosme
FINAL ON eso.order_status = eosme.id
LEFT JOIN
(
    SELECT DISTINCT
        management_status,
        tracking_no,
        shipped_time,
        source_code
    FROM rs_ods.oms_order_delivery_v AS ood
    FINAL
) AS ood ON ood.source_code = order_id
LEFT JOIN
(
    SELECT

        id,

        fid,

        currency_code,

        quantity_ordered,

        item_price,

        shipping_discount,

        promotion_discount,

        shipping_price,

        seller_sku,

        asin
    FROM e_rsjc.e_sale_order_item AS esoi
    FINAL
) AS esoi ON esoi.fid = eso.id
where toDate(update_date) >= date_sub(DAY, 1, today())

UNION ALL


SELECT

    concat('W-',ool.id) AS id,

    'WALMART' AS sales_channel,

    'WALMART' AS sale_platform,

    toString(oo.market_id) AS shop_id,

    concat(pm.display_name,
 ':',
 pm.country) AS shop_name,

    oo.order_date_cst - toIntervalHour(8) AS purchase_date_utc,

    oo.order_date AS purchase_date_market,

 --    toDateTime(substring(toString(toTimezone(purchase_date_utc,
 -- 'US/Pacific')),
 -- 1,
 -- 19)) AS purchase_date_pst,

    oo.purchase_order_id AS order_id,

    0 AS business_order,

    oo.order_type AS order_type,

    ifNull(if(ifNull(ool.oms_pushed_status,
 oo.oms_pushed_status) = 'CANCELED',
 '已取消',
 if(ood.management_status = '',
 '不发货',
 ood.management_status)),
 '未推单') AS status,

    eosm.platform_desc AS platform_status,

    ool.item_msku AS msku,

    ool.order_line_quantity AS quantity_ordered,

    oo.currency_code AS currency_code,

    ool.charge_item_price * quantity_ordered AS item_price,

    ool.charge_shipping_price AS shipping_price,

    0 AS shipping_price_platform_discount,

    0 AS shipping_price_seller_discount,

    0 AS platform_discount,

    abs(ool.refund_total_price) AS promotion_discount,

    0 AS tax,

    0 AS refund,

    0 AS returns,

    NULL AS returns_date,

    ood.tracking_no AS tracking_no,

    ood.shipped_time AS shipped_time,

    oo.shipping_address_country AS receiver_address_country,
    oo.shipping_address_state AS receiver_address_state,
    oo.shipping_address_city AS receiver_address_city,
    oo.shipping_address_address1 AS receiver_address_detail1,
    oo.shipping_address_address2 AS receiver_address_detail2,
    NULL AS receiver_address_detail3,
    oo.shipping_address_postal_code AS receive_postal_code,
    oo.shipping_address_name AS receiver_name,
    oo.shipping_phone AS receiver_phone,
    oo.buyer_id AS buyer_id,
    oo.customer_email_id AS buyer_account_email,
    oo.remarks AS remarks,
    oo.update_time AS update_date,
    oo.create_time AS create_date

FROM e_walmart.operation_order AS oo
FINAL
LEFT JOIN
(
    SELECT
        status,

        platform_desc
    FROM rs_ods.e_order_status_mapping
    FINAL
    WHERE platform_code = 'WALMART'
) AS eosm ON oo.status_updated = eosm.status
LEFT JOIN e_walmart.platform_market AS pm
FINAL ON oo.market_id = pm.id
LEFT JOIN e_walmart.operation_order_line AS ool
FINAL ON oo.id = ool.fid
LEFT JOIN
(
    SELECT DISTINCT
        management_status,
        tracking_no,
        shipped_time,
        source_code
    FROM rs_ods.oms_order_delivery_v AS ood
    FINAL
) AS ood ON ood.source_code = order_id
where toDate(update_date) >= date_sub(DAY, 1, today())

UNION ALL
SELECT

    concat('M-',oli.id) AS id,

    oi.platform_id AS sales_channel,

    espm.sale_platform AS sale_platform,

    oi.erp_shop_id AS shop_id,

    eri.shop_name AS shop_name,

    if(oi.platform_id IN ('SHEIN',
 'SHEIN_POP_MANAGED'),
 oi.order_allocate_time,
 oi.ordering_time) AS purchase_date_utc,

    if(oi.platform_id IN ('SHEIN',
 'SHEIN_POP_MANAGED'),
 oi.order_allocate_market_time,
 oi.ordering_market_time) AS purchase_date_market,

 --    toDateTime(substring(toString(toTimezone(if(oi.platform_id IN ('SHEIN',
 -- 'SHEIN_POP_MANAGED'),
 -- oi.order_allocate_time,
 -- oi.ordering_time),
 -- 'US/Pacific')),
 -- 1,
 -- 19)) AS purchase_date_pst,

    if(oi.platform_id IN ('SHOPIFY',
 'SHOPLINE',
 'TEAPPLIX'),
 oi.platform_order_number,
 oi.platform_order_id) AS order_id,

    0 AS business_order,

    '' AS order_type,

    if(oi.oms_order_status = 'CANCELLED',
 '已取消',
 if(ood.management_status = '',
 multiIf(oi.oms_push_status = 0,
 '未推单',
 oi.oms_push_status = 1,
 '待推送',
 oi.oms_push_status = 2,
 '推送成功',
 oi.oms_push_status = 3,
 '推送失败',
 oi.oms_push_status = 4,
 '待验证',
 NULL),
 ood.management_status)) AS status,

    emosm.platform_desc AS platform_status,

    oli.msku AS msku,

    ifNull(oli.buy_quantity,
 0) AS quantity_ordered,

    oi.currency AS currency_code,

    ifNull(oli.product_unit_price,
 0) * oli.buy_quantity AS item_price,

    ifNull(toDecimal64(if((quantity_ordered > 0) AND (oi.buy_total_count > 0), quantity_ordered / oi.buy_total_count, 1.) * toFloat64(oi.attribute7),
 8),
 toDecimal64(0.,
 8)) AS shipping_price,

    (ifNull(toDecimal64(oi.attribute7,
 8),
 toDecimal64(0.,
 8)) - ifNull(oi.buyer_pay_ship_fee,
 toDecimal64(0.,
 8))) - ifNull(toDecimal64(esout.shipping_fee_seller_discount,
 8),
 toDecimal64(0.,
 8)) AS shipping_price_platform_discount,

    (ifNull(toDecimal64(oi.attribute7,
 8),
 toDecimal64(0.,
 8)) - ifNull(oi.buyer_pay_ship_fee,
 toDecimal64(0.,
 8))) - ifNull(toDecimal64(esout.shipping_fee_platform_discount,
 8),
 toDecimal64(0.,
 8)) AS shipping_price_seller_discount,

    toDecimal64(ifNull(oi.platform_discount * if((quantity_ordered > 0) AND (oi.buy_total_count > 0), quantity_ordered / oi.buy_total_count, 1.),
 0.),
 8) AS platform_discount,

    toDecimal64(if(oli.product_discount_unit_price IS NULL,
 if(oi.discount_fee > 0,
 oi.discount_fee,
 0),
 (item_price - (((ifNull(oli.product_discount_unit_price, ifNull(oli.product_unit_price, 0)) * oli.buy_quantity) + shipping_price) -  toDecimal64(shipping_price_seller_discount * if((quantity_ordered > 0) AND (oi.buy_total_count > 0), quantity_ordered / oi.buy_total_count, 1.), 8) ) + platform_discount) + shipping_price),
 8) AS promotion_discount,

    oli.tax AS tax,

    if(oi.order_refund_status>0,1,0) AS refund,

    0 AS returns,

    NULL AS returns_date,

    ood.tracking_no AS tracking_no,

    ood.shipped_time,

    oi.receiver_address_country AS receiver_address_country,
    oi.receiver_address_state AS receiver_address_state,
    oi.receiver_address_city AS receiver_address_city,
    oi.receiver_address_detail1 AS receiver_address_detail1,
    oi.receiver_address_detail2 AS receiver_address_detail2,
    oi.receiver_address_detail3 AS receiver_address_detail3,
    oi.receiver_address_post_code AS receive_postal_code,
    oi.buyer_account_name AS receiver_name,
    oi.receiver_phone AS receiver_phone,
    oi.buyer_account_id AS buyer_id,
    oi.buyer_account_email AS buyer_account_email,
    NULL AS remarks,
    oi.UPDATED_TIME AS `update_date`,
    oi.CREATED_TIME AS `create_date`

FROM e_multiplatform.order_info AS oi
FINAL
LEFT JOIN rs_ods.e_mp_order_status_mapping AS emosm
FINAL ON oi.platform_order_status = emosm.platform_status
LEFT JOIN
(
    SELECT
        id,

        order_id AS fid,

        msku,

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
    SELECT *
    FROM rs_ods.oms_order_delivery_v
) AS ood ON (ood.source_code = order_id) AND (ood.source_line_no = oli.platform_order_line_id) AND (ood.erp_order_line_no = oli.id)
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
LEFT JOIN rs_dw.erp_shop_info AS eri
FINAL ON oi.erp_shop_id = toString(eri.shop_id)
LEFT JOIN rs_dw.e_sale_platform_mapping AS espm
FINAL ON oi.platform_id = espm.sale_channel
where toDate(update_date) >= date_sub(DAY, 1, today())

)

where id not in ('A-0','W-0','M-0')
;

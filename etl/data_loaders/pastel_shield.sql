
with t1 as (
SELECT 
    ship_date,
    id AS company_order_number,
    order_id,
    insert_time 
FROM rs_ods.e_sale_push_order_detail
WHERE ship_date BETWEEN addMonths(today(), -1) AND today()
    AND order_id NOT LIKE 'CS%'
    AND order_id NOT LIKE 'CA%'
),t2 as (
    select multiIf(order_type!='正常订单' or platform='Target',
                    toDateTime(substring(toString(toTimezone(order_date,'US/Pacific')),1,19)),
                   purchase_date_pst
                   ) AS order_date,state_update_date,sub_order_number order_item_id,company_order_number,
    concat(platform_order_number,' ',osodt.msku) company_order_number_2,
           order_type,platform,platform_order_number,
           order_state,lock_reason,
           osodt.msku msku,substring(recipient_name,1,30) as recipient_name,recipient_address,recipient_address_2,recipient_address_3,
           multiIf(duscm.state_code='', recipient_province_state, trim(duscm.state_code)) recipient_province_state,
           replaceRegexpOne(recipient_zip_code, '^\'', '') recipient_zip_code,shipping_sku,
           multiIf(
                   length(recipient_phone_number) < 10,
                   '8888888888',
                   recipient_phone_number
           ) recipient_phone_number,
           multiIf(
            recipient_country in ('CA','Canada'),'CA',
            recipient_country in ('United States','US','USA'),'US',
            recipient_country
           )recipient_country,recipient_city,msku_order_quantity,shipping_quantity,ship_without_temu_label
    from {{ df_1 }} osodt
    left join (select distinct order_id,purchase_date_pst from rs_dw.sale_msku_order_detail) smod 
    on osodt.platform_order_number=smod.order_id 
    left join rs_dw.dim_state_code_mapping duscm on upper(trim(osodt.recipient_province_state))=upper(trim(duscm.state_full_name))
    WHERE order_state='待发货'
),base_data AS (
    SELECT
        t2.company_order_number_2,
        t2.company_order_number,
        substring(t2.recipient_zip_code, 1, 3) AS zip3,
        t2.recipient_zip_code,
        CAST(sulrr_join.zone AS String) AS zone,
        CAST(sulrr_join.zone_2 AS Float64) AS zone_2,
        CAST(sulrr_join.zone_order AS Int32) AS order,
        t2.platform_order_number
    FROM t2
    LEFT JOIN (
        SELECT
            sulrr2.postal_code_first_three_digits,
            sulrr2.zone,
            sulrr2.zone_2,
            sszp.order AS zone_order
        FROM api_jdy.scc_us_logistics_region_rules sulrr2
        JOIN api_jdy.scc_same_zone_priority sszp
            ON sulrr2.zone = sszp.zone
    ) AS sulrr_join
        ON substring(t2.recipient_zip_code, 1, 3) = sulrr_join.postal_code_first_three_digits
    WHERE t2.recipient_country IN ('United States', 'US','USA')
      AND sulrr_join.zone_2 != 'NA'
),
with_cg_inserted AS (
    SELECT
        company_order_number_2,
        company_order_number,
        zip3,
        recipient_zip_code,
        zone,
        zone_2,
        order,
        platform_order_number
    FROM base_data

    UNION ALL

    -- 插入 CG仓美国
    SELECT
        company_order_number_2,
        company_order_number,
        zip3,
        recipient_zip_code,
        'CG仓美国' AS zone,
        6.5 AS zone_2,
        9999 AS order,
        platform_order_number
    FROM base_data
    WHERE zone_2 > 6
    GROUP BY
        company_order_number_2,
        company_order_number,
        zip3,
        recipient_zip_code,
        platform_order_number
),zone_ranked AS (
    SELECT
    *,
    row_number() OVER (
        PARTITION BY company_order_number_2, company_order_number, zip3
        ORDER BY zone_2 ASC, order ASC
    ) AS rn
FROM with_cg_inserted
ORDER BY company_order_number_2, rn
),primary_zones AS (
    SELECT
        company_order_number_2,
        company_order_number,
        recipient_zip_code,
        zone AS primary_zone,
        zone_2 AS primary_zone_2
    FROM zone_ranked
    WHERE rn = 1
),
     all_zones_data AS (
         SELECT
             company_order_number_2,
             company_order_number,
             recipient_zip_code,
             -- 收集所有备选 zone 和 zone_2 的组合排除主 zone
             groupArray(
                     tuple(zone, zone_2)
             ) AS zone_tuples
         FROM zone_ranked
         WHERE rn > 1  -- 只取备选 zone
         GROUP BY company_order_number_2, company_order_number, recipient_zip_code
     ),
     final_result AS (
         SELECT
             p.company_order_number_2,
             p.company_order_number,
             p.recipient_zip_code,
             p.primary_zone,
             p.primary_zone_2,
             -- 拼接备选 zone(保持顺序)
             arrayStringConcat(
                     arrayMap(x -> x.1, a.zone_tuples),
                     ', '
             ) AS all_zones,
             -- 拼接备选 zone_2(保持顺序)
             arrayStringConcat(
                     arrayMap(x -> x.2, a.zone_tuples),
                     ', '
             ) AS all_zone_2s
         FROM primary_zones p
                  LEFT JOIN all_zones_data a
                            ON p.company_order_number_2 = a.company_order_number_2
                                AND p.company_order_number = a.company_order_number
                                AND p.recipient_zip_code = a.recipient_zip_code
     ),t4 as (
    select
        company_order_number_2,company_order_number
         ,if(tb.products_id = '' or tb.products_id is null, '-', tb.products_id) as pid,
         msku_order_quantity shipping_quantity
    from t2
             LEFT JOIN (select upper(t.msku)msku, max(spu)spu,max(products_id)products_id,
             max(project_leader)project_leader 
             from rs_dw.e_products_mapping t group by upper(t.msku))tb
                       on upper(t2.msku) = tb.msku  --关联msku,获取PID
    where (tb.products_id not like 'B%' or tb.products_id is null) and t2.platform != 'Wayfair'
    union all
    select
        company_order_number_2,company_order_number
         ,tb.commodity_id as pid,(msku_order_quantity*commodity_quantity) shipping_quantity
    from
        (
            select
                company_order_number_2,company_order_number
                 ,if(tb.products_id = '', '-', tb.products_id) as pid,msku_order_quantity
            from t2
                     LEFT JOIN (select upper(t.msku)msku, max(spu)spu,max(products_id)products_id,max(project_leader)project_leader from rs_dw.e_products_mapping t group by upper(t.msku))tb
                               on upper(t2.msku) = tb.msku --关联msku,获取BID
            where tb.products_id like 'B%' and platform != 'Wayfair'
            ) ta
            left join rs_dw.product_cid_combination_mapping tb
                      on ta.pid = tb.combination_id
),t5 as (
    SELECT company_order_number_2,company_order_number,zone,id,zone_2,all_zones,
           all_zone_2s
    from
        (SELECT
             company_order_number_2,
             company_order_number,
             recipient_zip_code,
             primary_zone zone,
             toString(primary_zone_2) zone_2,
             all_zones,
             all_zone_2s
         FROM final_result
         union all
         select company_order_number_2,company_order_number,recipient_province_state,
                multiIf
                (
                        recipient_province_state in ('AB','BC','Alberta','British Columbia'),'加西',
                        '加东'
                ) zone,'',multiIf
                (
                        recipient_province_state in ('AB','BC','Alberta','British Columbia'),'加东,CG加拿大',
                        '加西,CG加拿大'
                ),''
         from t2
         where  recipient_country in ('Canada','CA')
         union all
         select company_order_number_2,company_order_number,recipient_province_state,
                '欧盟' zone,'','欧盟',''
         from t2
         where  recipient_country not in ('Canada','CA','United States', 'US','USA')
            ) t left join newsku.area_info ai on t.`zone` =ai.name
),t3 as (
    select
        t2.company_order_number,company_order_number_2,'物流锁定' order_state,'疑似公司重复' lock_reason
    from t2 join t1 on t2.company_order_number=t1.company_order_number
    UNION all
        select company_order_number,company_order_number_2,
           '物流锁定' AS order_state,
           '邮编异常' AS lock_reason
    from t2
    WHERE
        length(recipient_zip_code)<4
    union all
    select company_order_number, company_order_number_2,'物流锁定' order_state,'疑似客户重复' lock_reason
    from t2
    where (msku,recipient_name, recipient_address, recipient_address_2, recipient_address_3) in (
        SELECT
        msku,
        recipient_name,
        recipient_address,
        recipient_address_2,
        recipient_address_3
    FROM t2
    WHERE  msku != '-'
    GROUP BY
        msku,
        recipient_name,
        recipient_address,
        recipient_address_2,
        recipient_address_3
    HAVING count(*) > 1
     )
    union all
    select company_order_number,company_order_number_2,
           '物流锁定' AS order_state,
           '地址问题' AS lock_reason
    from t2
    WHERE
        empty(recipient_address)
      AND empty(recipient_address_2)
      AND empty(recipient_address_3)
    union all
    select
        company_order_number,company_order_number_2,'物流锁定' order_state,'超偏远' lock_reason
    from t2
             join api_jdy.scc_ultra_remote_areas_details_us
                  on recipient_province_state=consignee_province_state
    where recipient_country in ('United States','US')
    union all
    select
        company_order_number,company_order_number_2,'物流锁定' order_state,'超偏远' lock_reason
    from t2
             join api_jdy.scc_remote_areas_details_canada
                  on substring(recipient_zip_code, 1, 3)=zip_code_first_3_digits
    where recipient_country in ('CA','Canada')
    union all
    select company_order_number,company_order_number_2,'物流锁定' order_state,'卡派商品' lock_reason
    from t4 join
         (
             select distinct commodity_id_combination_id
             from api_jdy.rsjc_commodity_id_combination_id
             where toDate(toTimeZone(toDateTime(createtime), 'Asia/Shanghai')) =  (
                 SELECT max(toDate(toTimeZone(toDateTime(createtime), 'Asia/Shanghai')))
                 FROM api_jdy.rsjc_commodity_id_combination_id
             ) and transport_method='卡派'
             ) rcici on t4.pid=rcici.commodity_id_combination_id
    union all
    select company_order_number,company_order_number_2,'物流锁定' order_state,'映射缺失' lock_reason
    from t4 left join t2 on t4.company_order_number=t2.company_order_number
    where (pid='已停售' or pid='-' ) and  t2.order_type like '%正常订单%'
)
select
     order_date,state_update_date,t2.company_order_number,t2.company_order_number_2,
     if(t2.order_type not like '正常订单%','-',pid) pid,
     t2.msku,msku_order_quantity,
    order_type,t2.platform,platform_order_number,order_item_id,
    multiIf(t3.order_state !='',t3.order_state,
            t2.order_state) AS order_state,multiIf(t3.lock_reason !='',t3.lock_reason,
                                                   t2.lock_reason)  AS lock_reason,recipient_name,recipient_address,recipient_address_2,recipient_address_3,
    recipient_province_state,if(recipient_country in ('US','CA') AND LENGTH(recipient_zip_code)=4,concat('0', recipient_zip_code),recipient_zip_code) recipient_zip_code,
    recipient_phone_number,recipient_country,recipient_city,t2.shipping_sku,
    t5.zone zone,t5.id id,t5.zone_2 zone_2,	
  if(
    position(t5.all_zones, 'CG仓美国') = 0 AND position(zone, '美') > 0,
    concat(t5.all_zones, ',CG仓美国'),
    t5.all_zones
  ) all_zones,t5.all_zone_2s all_zone_2s,specified_shipping_program_code,pid_bid_matching_verification,
if(t2.order_type not like '正常订单%',t2.shipping_quantity,t4.shipping_quantity) shipping_quantity,
if(t3.lock_reason in ('疑似公司重复','邮编异常','超偏远','地址问题','映射缺失'),'否','是'),
replaceRegexpAll(concat(t5.zone,',',t5.all_zones),'(.*?)(,\\s*)?CG.*','\\1') overseas_warehouse_area,ship_without_temu_label,today()+1
from t2
         left join t3 on t2.company_order_number_2=t3.company_order_number_2 and t2.company_order_number=t3.company_order_number
         left join t4 on t2.company_order_number_2=t4.company_order_number_2 and t2.company_order_number=t4.company_order_number
         left join t5 on t2.company_order_number_2=t5.company_order_number_2 and t2.company_order_number=t5.company_order_number
         left join (select * from (
                                      select *, row_number() over(partition by msku, platform order by createtime desc)rn from
                                          api_jdy.rsjc_msku_commodity_id_combination_id
                                      where toDate(toTimeZone(toDateTime(createtime), 'Asia/Shanghai')) =  (
                                          SELECT max(toDate(toTimeZone(toDateTime(createtime), 'Asia/Shanghai')))
                                          FROM api_jdy.rsjc_msku_commodity_id_combination_id
                                      )
                                      )t
                    where rn = 1) epm on t2.msku=epm.msku and t2.platform=epm.platform
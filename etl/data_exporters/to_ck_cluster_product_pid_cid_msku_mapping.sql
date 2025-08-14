-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table rs_oms.product_pid_cid_msku_mapping;


insert into rs_oms.product_pid_cid_msku_mapping
with t1 as (
SELECT  createdate,project_leader,msku_manager,msku,product_id_combination_id,
platform,platform_code,shop,shop_code,site,site_code,shipment_sku_transitional_period_only,
number_of_skus_shipped_transitional_period_only,create_time,update_time 
from rs_ods.products_new_product_id_combination_id_msku_jdy where flowstate !='0'
union all
select  createdate,project_leader,msku_manager,msku,product_id_combination_id,
platform,platform_code,shop,shop_code,site,site_code,'' shipment_sku_transitional_period_only,
'' number_of_skus_shipped_transitional_period_only,create_time,update_time 
from rs_ods.products_initial_msku_product_id_combination_id_jdy 
),
t2 AS (
SELECT 
    msku,
    modified_product_id_combination_id,
    modified_msku_manager,
    project_leader,
    platform,
    modified_shipping_sku_transitional_period_only,
    modified_number_of_skus_shipped_transitional_period_only,
    `update`
FROM 
    (SELECT 
        msku,
        modified_product_id_combination_id,
        modified_msku_manager,
        project_leader,
        platform,
        modified_shipping_sku_transitional_period_only,
        modified_number_of_skus_shipped_transitional_period_only,
        `update`,
        ROW_NUMBER() OVER (PARTITION BY msku, platform ORDER BY `update` DESC) as rn
    FROM 
        rs_ods.products_modification_product_id_combination_id_msku_jdy where flowstate !='0' and update<='2025-01-17 19:38:24') ranked_data WHERE 
    rn = 1
),
t10 AS (
SELECT 
    msku,
    modified_product_id_combination_id,
    modified_msku_manager,
    project_leader,
    platform,
    modified_shipping_sku_transitional_period_only,
    modified_number_of_skus_shipped_transitional_period_only,
    `update`
FROM 
    (SELECT 
        msku,
        modified_product_id_combination_id,
        modified_msku_manager,
        project_leader,
        platform,
        modified_shipping_sku_transitional_period_only,
        modified_number_of_skus_shipped_transitional_period_only,
        `update`,
        ROW_NUMBER() OVER (PARTITION BY msku, platform ORDER BY `update` DESC) as rn
    FROM 
        rs_ods.products_modification_product_id_combination_id_msku_jdy where flowstate !='0' and update>='2025-01-17 19:40:29') ranked_data WHERE 
    rn = 1
),
t3 as (
select t1.createdate,t1.create_time,t1.update_time,t1.msku,if(empty(t1.platform), '-', t1.platform) AS platform,if(empty(t1.shop), '-', t1.shop) AS shop,
if(empty(modified_product_id_combination_id),product_id_combination_id,modified_product_id_combination_id) AS product_id_combination_id,
if(or(empty(t1.site_code), empty(t1.site)), '-', t1.site) AS site,if(empty(t2.modified_msku_manager), t1.msku_manager, t2.modified_msku_manager) AS msku_manager,
if(and(empty(t2.modified_shipping_sku_transitional_period_only),empty(t1.shipment_sku_transitional_period_only)),'-',if(empty(t2.modified_shipping_sku_transitional_period_only),t1.shipment_sku_transitional_period_only,t2.modified_shipping_sku_transitional_period_only)) shipment_sku_transitional_period_only,
if(and(empty(t2.modified_number_of_skus_shipped_transitional_period_only),empty(number_of_skus_shipped_transitional_period_only)),'-',if(empty(t2.modified_number_of_skus_shipped_transitional_period_only),number_of_skus_shipped_transitional_period_only,t2.modified_number_of_skus_shipped_transitional_period_only)) number_of_skus_shipped_transitional_period_only
from t1 LEFT JOIN t2 on t1.msku=t2.msku and t1.platform=t2.platform),
t4 as (
select t3.createdate,t3.create_time,t3.update_time,msku,msku_manager,platform,shop,site,product_id_combination_id, if(empty(a.shipment_sku),shipment_sku_transitional_period_only,a.shipment_sku) AS shipment_sku,
if(empty(a.quantity_of_shipped_sku_items),number_of_skus_shipped_transitional_period_only,a.quantity_of_shipped_sku_items) AS quantity_of_shipped_sku_items
from t3 left join 
(SELECT DISTINCT msku,shipment_sku,quantity_of_shipped_sku_items
from rs_ods.products_offline_split_order_form_jdy) a on t3.msku=a.msku
),
t5 as (select  
if(empty(modified_shipping_sku_transitional_period_only),shipment_sku,modified_shipping_sku_transitional_period_only) shipment_sku,
if(empty(modified_number_of_skus_shipped_transitional_period_only),quantity_of_shipped_sku_items,modified_number_of_skus_shipped_transitional_period_only) quantity_of_shipped_sku_items,
 CASE 
        WHEN platform = 'Amazon' THEN 'AM'
        WHEN platform = 'Wayfair' THEN 'WF'
        WHEN platform = 'Walmart' THEN 'WM'
        WHEN platform = 'Temu' THEN 'TM'
        WHEN platform = 'Tiktok' THEN 'TK'
        WHEN platform = 'Shein' THEN 'SH'
        WHEN platform = '独立站' THEN 'IN'
        ELSE '-'
    END AS platform_code,
if(empty(t10.modified_msku_manager), msku_manager, t10.modified_msku_manager) AS msku_manager,
if(empty(modified_product_id_combination_id),product_id_combination_id,modified_product_id_combination_id) AS product_id_combination_id,
t4.createdate,t4.create_time,t4.update_time,
msku,platform,shop,site
from t4 left join t10 on t4.msku=t10.msku and t4.platform=t10.platform),
t6 as (select commodity_name,commodity_id,secondary_category_code,accessory_products,commodity_spu,marketing_manager,
toString(create_time) create_time,createdate,toString(update_time) update_time
from (select *,ROW_NUMBER() OVER (PARTITION BY commodity_id ORDER BY createdate) AS rn
from (SELECT commodity_name,commodity_id,secondary_category_code,accessory_products,commodity_spu,marketing_manager,
create_time,createdate,update_time 
from rs_ods.products_output_one_on_one_addition_jdy where does_marketing_accept_it='是' and flowstate !='0' and is_delete=''
union all
select product_name as commodity_name,product_id as commodity_id,secondary_category_code,
accessory_products,after_importing_the_product,details_head_of_marketing marketing_manager,create_time,create_date createdate,update_time 
from rs_ods.products_output_one_to_many_mapping_original_product_id_jdy 
where whether_marketing_is_accepted_or_not ='是' and flowstate !='0') combined_data) ranked_data WHERE rn=1
UNION ALL 
select DISTINCT combination_name commodity_name,combination_id commodity_id,secondary_category_code,'否' accessory_products,combination_spu,project_leader,
create_time,createdate,update_time
from rs_ods.products_combination_id_jdy  
),
t7 as (select commodity_id,secondary_category_code,accessory_products,if(empty(name_modified),commodity_name,name_modified) commodity_name,
if(empty(project_leader_revised),marketing_manager,project_leader_revised) marketing_manager,
if(empty(commodity_manager_modified),'-',commodity_manager_modified) secondary_marketing_manager,
if(empty(spu_modified),commodity_spu,spu_modified) commodity_spu,t6.createdate,t6.create_time,t6.update_time
from t6 left join (
select createdate,create_time,update_time,spu_modified,product_id_combination_id,name_modified,project_leader_revised,commodity_manager_modified,
product_manager_modified from (
select *,ROW_NUMBER() OVER (PARTITION BY product_id_combination_id ORDER BY createdate desc) AS rn
from (
select createdate,create_time,update_time,spu_modified,product_id_combination_id,name_modified,project_leader_revised,commodity_manager_modified,
product_manager_modified
from rs_ods.products_id_combination_id_Information_update_jdy where flowstate !='0'
)) where rn=1) piciiuj on t6.commodity_id=piciiuj.product_id_combination_id),
t8 as (select  if(left(commodity_id, 1) = 'P','商品','组合') AS type,commodity_spu,commodity_id,commodity_name,marketing_manager,secondary_marketing_manager,
product_group,first_level_category_name,secondary_category_name,seasonal,accessory_products,t7.createdate,t7.create_time,t7.update_time
from t7 left join (select DISTINCT  secondary_category_code,product_group,seasonal,first_level_category_name,
secondary_category_name
from rs_ods.product_category_jdy) pcj on t7.secondary_category_code=pcj.secondary_category_code
),t9 as (
select t5.createdate,t5.create_time,t5.update_time,msku,platform,shop,site,type,commodity_spu,t5.product_id_combination_id,commodity_name,
marketing_manager,secondary_marketing_manager,msku_manager,shipment_sku,quantity_of_shipped_sku_items,product_group,first_level_category_name,secondary_category_name,
seasonal,accessory_products,platform_code
from t5 left join t8 on t5.product_id_combination_id=t8.commodity_id
)
select createdate,
toDateTime(create_time),
toDateTime(update_time),
msku,
platform,
shop,
site,
`type`,
product_id_combination_id,
commodity_spu,
commodity_name,
style_level,
marketing_manager,
secondary_marketing_manager,
msku_manager,
shipment_sku,
quantity_of_shipped_sku_items,
product_group,
first_level_category_name,
secondary_category_name,
seasonal,
accessory_products,
platform_code
from t9 left join (select product_spu,style_level
from (select product_spu,style_level,
ROW_NUMBER() OVER (PARTITION BY product_spu ORDER BY `update` DESC) as rn
from rs_ods.products_spu_level_jdy) where rn=1) pslj on t9.commodity_spu=pslj.product_spu where msku !='';


truncate table rs_dw.product_pid_cid_msku_mapping;


insert into rs_dw.product_pid_cid_msku_mapping
with t1 as (
SELECT  createdate,project_leader,msku_manager,msku,product_id_combination_id,
platform,platform_code,shop,shop_code,site,site_code,shipment_sku_transitional_period_only,
number_of_skus_shipped_transitional_period_only,create_time,update_time 
from rs_ods.products_new_product_id_combination_id_msku_jdy where flowstate !='0'
union all
select  createdate,project_leader,msku_manager,msku,product_id_combination_id,
platform,platform_code,shop,shop_code,site,site_code,'' shipment_sku_transitional_period_only,
'' number_of_skus_shipped_transitional_period_only,create_time,update_time 
from rs_ods.products_initial_msku_product_id_combination_id_jdy 
),
t2 AS (
SELECT 
    msku,
    modified_product_id_combination_id,
    modified_msku_manager,
    project_leader,
    platform,
    modified_shipping_sku_transitional_period_only,
    modified_number_of_skus_shipped_transitional_period_only,
    `update`
FROM 
    (SELECT 
        msku,
        modified_product_id_combination_id,
        modified_msku_manager,
        project_leader,
        platform,
        modified_shipping_sku_transitional_period_only,
        modified_number_of_skus_shipped_transitional_period_only,
        `update`,
        ROW_NUMBER() OVER (PARTITION BY msku, platform ORDER BY `update` DESC) as rn
    FROM 
        rs_ods.products_modification_product_id_combination_id_msku_jdy where flowstate !='0' and update<='2025-01-17 19:38:24') ranked_data WHERE 
    rn = 1
),
t10 AS (
SELECT 
    msku,
    modified_product_id_combination_id,
    modified_msku_manager,
    project_leader,
    platform,
    modified_shipping_sku_transitional_period_only,
    modified_number_of_skus_shipped_transitional_period_only,
    `update`
FROM 
    (SELECT 
        msku,
        modified_product_id_combination_id,
        modified_msku_manager,
        project_leader,
        platform,
        modified_shipping_sku_transitional_period_only,
        modified_number_of_skus_shipped_transitional_period_only,
        `update`,
        ROW_NUMBER() OVER (PARTITION BY msku, platform ORDER BY `update` DESC) as rn
    FROM 
        rs_ods.products_modification_product_id_combination_id_msku_jdy where flowstate !='0' and update>='2025-01-17 19:40:29') ranked_data WHERE 
    rn = 1
),
t3 as (
select t1.createdate,t1.create_time,t1.update_time,t1.msku,if(empty(t1.platform), '-', t1.platform) AS platform,if(empty(t1.shop), '-', t1.shop) AS shop,
if(empty(modified_product_id_combination_id),product_id_combination_id,modified_product_id_combination_id) AS product_id_combination_id,
if(or(empty(t1.site_code), empty(t1.site)), '-', t1.site) AS site,if(empty(t2.modified_msku_manager), t1.msku_manager, t2.modified_msku_manager) AS msku_manager,
if(and(empty(t2.modified_shipping_sku_transitional_period_only),empty(t1.shipment_sku_transitional_period_only)),'-',if(empty(t2.modified_shipping_sku_transitional_period_only),t1.shipment_sku_transitional_period_only,t2.modified_shipping_sku_transitional_period_only)) shipment_sku_transitional_period_only,
if(and(empty(t2.modified_number_of_skus_shipped_transitional_period_only),empty(number_of_skus_shipped_transitional_period_only)),'-',if(empty(t2.modified_number_of_skus_shipped_transitional_period_only),number_of_skus_shipped_transitional_period_only,t2.modified_number_of_skus_shipped_transitional_period_only)) number_of_skus_shipped_transitional_period_only
from t1 LEFT JOIN t2 on t1.msku=t2.msku and t1.platform=t2.platform),
t4 as (
select t3.createdate,t3.create_time,t3.update_time,msku,msku_manager,platform,shop,site,product_id_combination_id, if(empty(a.shipment_sku),shipment_sku_transitional_period_only,a.shipment_sku) AS shipment_sku,
if(empty(a.quantity_of_shipped_sku_items),number_of_skus_shipped_transitional_period_only,a.quantity_of_shipped_sku_items) AS quantity_of_shipped_sku_items
from t3 left join 
(SELECT DISTINCT msku,shipment_sku,quantity_of_shipped_sku_items
from rs_ods.products_offline_split_order_form_jdy) a on t3.msku=a.msku
),
t5 as (select  
if(empty(modified_shipping_sku_transitional_period_only),shipment_sku,modified_shipping_sku_transitional_period_only) shipment_sku,
if(empty(modified_number_of_skus_shipped_transitional_period_only),quantity_of_shipped_sku_items,modified_number_of_skus_shipped_transitional_period_only) quantity_of_shipped_sku_items,
 CASE 
        WHEN platform = 'Amazon' THEN 'AM'
        WHEN platform = 'Wayfair' THEN 'WF'
        WHEN platform = 'Walmart' THEN 'WM'
        WHEN platform = 'Temu' THEN 'TM'
        WHEN platform = 'Tiktok' THEN 'TK'
        WHEN platform = 'Shein' THEN 'SH'
        WHEN platform = '独立站' THEN 'IN'
        ELSE '-'
    END AS platform_code,
if(empty(t10.modified_msku_manager), msku_manager, t10.modified_msku_manager) AS msku_manager,
if(empty(modified_product_id_combination_id),product_id_combination_id,modified_product_id_combination_id) AS product_id_combination_id,
t4.createdate,t4.create_time,t4.update_time,
msku,platform,shop,site
from t4 left join t10 on t4.msku=t10.msku and t4.platform=t10.platform),
t6 as (select commodity_name,commodity_id,secondary_category_code,accessory_products,commodity_spu,marketing_manager,
toString(create_time) create_time,createdate,toString(update_time) update_time
from (select *,ROW_NUMBER() OVER (PARTITION BY commodity_id ORDER BY createdate) AS rn
from (SELECT commodity_name,commodity_id,secondary_category_code,accessory_products,commodity_spu,marketing_manager,
create_time,createdate,update_time 
from rs_ods.products_output_one_on_one_addition_jdy where does_marketing_accept_it='是' and flowstate !='0' and is_delete=''
union all
select goods_name as commodity_name,goods_id as commodity_id,secondary_category_code,
accessory_products,goods_spu,marketing_manager,create_time,create_date createdate,update_time 
from rs_ods.product_addition_jdy 
where marketing_acceptance ='是' and flowstate !='0') combined_data) ranked_data WHERE rn=1
UNION ALL 
select DISTINCT combination_name commodity_name,combination_id commodity_id,secondary_category_code,'否' accessory_products,combination_spu,project_leader,
create_time,createdate,update_time
from rs_ods.products_combination_id_jdy  
),
t7 as (select commodity_id,secondary_category_code,accessory_products,if(empty(name_modified),commodity_name,name_modified) commodity_name,
if(empty(project_leader_revised),marketing_manager,project_leader_revised) marketing_manager,
if(empty(commodity_manager_modified),'-',commodity_manager_modified) secondary_marketing_manager,
if(empty(spu_modified),commodity_spu,spu_modified) commodity_spu,t6.createdate,t6.create_time,t6.update_time
from t6 left join (
select createdate,create_time,update_time,spu_modified,product_id_combination_id,name_modified,project_leader_revised,commodity_manager_modified,
product_manager_modified from (
select *,ROW_NUMBER() OVER (PARTITION BY product_id_combination_id ORDER BY createdate desc) AS rn
from (
select createdate,create_time,update_time,spu_modified,product_id_combination_id,name_modified,project_leader_revised,commodity_manager_modified,
product_manager_modified
from rs_ods.products_id_combination_id_Information_update_jdy where flowstate !='0'
)) where rn=1) piciiuj on t6.commodity_id=piciiuj.product_id_combination_id),
t8 as (select  if(left(commodity_id, 1) = 'P','商品','组合') AS type,commodity_spu,commodity_id,commodity_name,marketing_manager,secondary_marketing_manager,
product_group,first_level_category_name,secondary_category_name,seasonal,accessory_products,t7.createdate,t7.create_time,t7.update_time
from t7 left join (select DISTINCT  secondary_category_code,product_group,seasonal,first_level_category_name,
secondary_category_name
from rs_ods.product_category_jdy) pcj on t7.secondary_category_code=pcj.secondary_category_code
),t9 as (
select t5.createdate,t5.create_time,t5.update_time,msku,platform,shop,site,type,commodity_spu,t5.product_id_combination_id,commodity_name,
marketing_manager,secondary_marketing_manager,msku_manager,shipment_sku,quantity_of_shipped_sku_items,product_group,first_level_category_name,secondary_category_name,
seasonal,accessory_products,platform_code
from t5 left join t8 on t5.product_id_combination_id=t8.commodity_id
)
select createdate,
toDateTime(create_time),
toDateTime(update_time),
msku,
platform,
shop,
site,
`type`,
product_id_combination_id,
commodity_spu,
commodity_name,
style_level,
marketing_manager,
secondary_marketing_manager,
msku_manager,
shipment_sku,
quantity_of_shipped_sku_items,
product_group,
first_level_category_name,
secondary_category_name,
seasonal,
accessory_products,
platform_code
from t9 left join (select product_spu,style_level
from (select product_spu,style_level,
ROW_NUMBER() OVER (PARTITION BY product_spu ORDER BY `update` DESC) as rn
from rs_ods.products_spu_level_jdy) where rn=1) pslj on t9.commodity_spu=pslj.product_spu where msku !='';
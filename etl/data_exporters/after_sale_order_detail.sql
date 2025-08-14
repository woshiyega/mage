drop table rs_dw.error_resend_order_makeup_t;
create table rs_dw.error_resend_order_makeup_t engine = Memory as 
select * from rs_dw.error_resend_order_makeup;


truncate table rs_dw.sale_order_msku_with_rma_management_all_group_t;
insert into rs_dw.sale_order_msku_with_rma_management_all_group_t
select 
lower(hex(MD5(concat(ta.order_id,ifnull(ta.msku,''))))) as id
, ta.order_id as order_id
, ta.msku as msku
, ta.purchase_date
, ta.settlement_date settlement_date
, ta.quantity as quantity
, ta.sum_total_sales as total_sales
, abs(ifnull(ta.sum_refund,0)) as refund
, tc.sku as sku
, tc.supplier_code as supplier_code
, tc.supplier_name as supplier_name
, td.spu  as spu
, td.products_org as products_org
, td.first_level_category_name as first_level_category_name
, td.secondary_category_name as secondary_category_name
, td.style_level as style_level
, td.products_id as products_id
-- , te.`数量` as `补发货数量`
-- , te.`配件` as `补配件数量`
-- , te.`售后总成本` as `补发货金额`
-- , te.`是否测评订单` as `是否测评订单`
, if(te.`数量` = 0, mk.`数量`, te.`数量`) as `补发货数量`
, if(te.`配件` = 0, mk.`配件`, te.`配件`) as `补配件数量`
, if(ifnull(te.`补配件成本`,0) = 0, mk.`补配件成本`, ifnull(te.`补配件成本`,0)) as `补配件成本`
, if(te.`补货成本` = 0, mk.`补货成本`, te.`补货成本`) as `补货成本`
, if(te.`售后总成本` = 0, mk.`售后总成本`, te.`售后总成本`) as `补发货金额`
, if(    if(te.`是否测评订单` = '', mk.`是否测评订单`, te.`是否测评订单`)='', '否', if(te.`是否测评订单` = '', mk.`是否测评订单`, te.`是否测评订单`)     ) as `是否测评订单`
, tac.ac_str as ac_str
, rma.ticket_number as ticket_number
, rma.recode_date as recode_date
, rma.operations_manager as operations_manager
, rma.type as type
, rma.label as label
, rma.label_remarks as label_remarks
, rma.rma_reason as rma_reason
, rma.record_name as record_name
, rma.tag_code1_name as tag_code1_name
, rma.tag_code2_name as tag_code2_name
, rma.tag_code3_name as tag_code3_name
, rv.`store_name` 
, rv.`feedback_type` 
, rv.`title` 
, rv.`content` 
, rv.`title_trans`
, rv.`content_trans`
, rv.`star`
, rv.`star_final`
, rv.`review_date`
, rv.`人工归因(版本)`
, rv.`人工归因(一级)`
, rv.`人工归因(二级)`
, rv.`人工归因(三级)`
, rv.`AI归因(版本)`
, rv.`AI归因(一级)`
, rv.`AI归因(二级)`
, rv.`AI归因(三级)`
, now()
, now()
from 
(
select order_id, msku, max(purchase_date)purchase_date , max(settlement_date)settlement_date
, sum(total_sales)sum_total_sales, sum(ifnull(refund,0))sum_refund, sum(quantity) as quantity
from rs_dw.date_range_report_fina 
where sales_channel='AMAZON' and (year(purchase_date_utc)>=2024 or year(settlement_date_utc)>=2024) and (total_sales <> 0 or refund <> 0)
group by order_id, msku
)ta
left join rs_dw.e_sale_order_supplier_group tc 
on ta.order_id = tc.order_id and ta.msku = tc.msku
left join (select seller_sku, spu, products_id, products_org, first_level_category_name, secondary_category_name, style_level
from rs_dw.crm_productid_mapping 
group by seller_sku, spu, products_id, products_org, first_level_category_name, secondary_category_name, style_level)td
on ta.msku = td.seller_sku
left join rs_dw.order_msku_resend_v te 
on ta.order_id = te.order_id and ta.msku = te.msku
left join rs_dw.order_accessories_mapping tac 
on ta.order_id = tac.order_id 
left join (
  select order_id
  , arrayStringConcat(
          arraySort(arrayDistinct(
              arrayFilter(
                  x -> x != '',
                  groupArray(ticket_number)
              )
          )),
          ','
      ) AS ticket_number
  , max(record_date) as recode_date
  , msku
  , spu
  , arrayStringConcat(
          arraySort(arrayDistinct(
              arrayFilter(
                  x -> x != '',
                  groupArray(operations_manager)
              )
          )),
          ','
      ) AS operations_manager
  , arrayStringConcat(
          arraySort(arrayDistinct(
                  groupArray(type)
           )),
          ','
          ) as type
  , arrayStringConcat(
          arraySort(arrayDistinct(
                  groupArray(label)
           )),
          ','
          ) as label
  , arrayStringConcat(
          arraySort(arrayDistinct(
                  groupArray(label_remarks)
           )),
          ','
          ) as label_remarks
  , arrayStringConcat(
          arraySort(arrayDistinct(
                  groupArray(rma_reason)
           )),
          ','
          ) as rma_reason
  , arrayStringConcat(
          arraySort(arrayDistinct(
                  groupArray(record_name)
           )),
          ','
          ) as record_name
  , IFNULL(refund_amount,0) as refund_amount
  , arrayStringConcat(
          arraySort(arrayDistinct(
                  groupArray(tag_code1_name)
           )),
          ','
          ) as tag_code1_name
  , arrayStringConcat(
          arraySort(arrayDistinct(
                  groupArray(tag_code2_name)
           )),
          ','
          ) as tag_code2_name
  , arrayStringConcat(
          arraySort(arrayDistinct(
                  groupArray(tag_code3_name)
           )),
          ','
          ) as tag_code3_name
  , ac_str
  from ( select distinct * from rs_dw.sale_rma_management )
  group by order_id, msku, spu, refund_amount, ac_str
)rma 
on ta.order_id = rma.order_id and ta.msku = rma.msku 
left join rs_dw.error_resend_order_makeup_t mk 
on ta.order_id = mk.order_id and ta.msku = mk.msku
left join rs_dw.crm_customer_feedback_review rv 
on ta.order_id = rv.order_id and ta.msku = rv.msku
;
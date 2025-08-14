-- Docs: https://docs.mage.ai/guides/sql-blocks
select msku, --ess.asin asin, 
    sum(a.refund_quantity) refund_quantity, sum(a.order_quantity) order_quantity from (
    select concat(msku, '') msku, sum(quantity) refund_quantity, count(order_id) order_quantity from rs_dw.sale_order_fee_refund sofr
    where refund_date_pst between 
    date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), INTERVAL 183 day) 
    and date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), INTERVAL 1 day) 
    and sale_platform in ('AMAZON', 'WAYFAIR')
    group by msku -- where msku='1063020025A+26A+1063050108A+109A-BLYA'
) a 
left join (select distinct seller_sku, asin from e_rsjc.e_sale_selling) ess
on a.msku=ess.seller_sku -- and ess.rn=1
-- where asin is not Null
-- and asin='B0DLJY2D98'  -- asin下有多个msku需要汇总
group by msku--, asin
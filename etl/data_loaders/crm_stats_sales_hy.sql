-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
    sod.msku msku,
    sod.asin asin,
    sum(sod.quantity_ordered) sale_quantity,
    max(sod.item_price /sod.quantity_ordered) max_item_price,
    min(sod.item_price /sod.quantity_ordered) min_item_price,
    toDecimal128(avg(sod.item_price /sod.quantity_ordered),8) avg_item_price,
    sum(sod.item_price) total_sales,
    count(distinct toYYYYMMDD(sod.purchase_date_pst)) sale_days
from rs_dw.sale_order_detail_msku_full sod
where sod.quantity_ordered >0 and sod.purchase_date_pst between 
date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), INTERVAL 183 day) 
and date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), INTERVAL 1 day) 
and sale_platform in ('AMAZON', 'WAYFAIR')
and sod.item_price>0
group by sod.msku, sod.asin
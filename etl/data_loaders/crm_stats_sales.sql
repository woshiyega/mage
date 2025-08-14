-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
    sod.msku msku,
    sod.asin asin,
    if(isNull(variation_asin) or variation_asin='', sod.asin, variation_asin) parent_asin,
    sum(sod.quantity_ordered) sale_quantity,
    max(sod.item_price / sod.quantity_ordered) max_item_price,
    min(sod.item_price /sod.quantity_ordered) min_item_price,
    toDecimal128(avg(sod.item_price /sod.quantity_ordered),8) avg_item_price,
    sum(sod.item_price) total_sales,
    count(distinct toYYYYMMDD(sod.purchase_date_pst)) sale_days
from rs_dw.sale_order_detail_msku_full sod
left join (select distinct asin, seller_sku msku, variation_asin, market_id from e_rsjc.e_sale_selling) ess on sod.asin=ess.asin and sod.market_id=toString(ess.market_id)
where item_price>0	and sale_platform in ('AMAZON', 'WAYFAIR')
group by sod.msku, sod.asin, variation_asin
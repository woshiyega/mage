-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
    drrf.msku msku,
    -- ess.asin asin,
    -- if(isNull(variation_asin) or variation_asin='', ess.asin, variation_asin) parent_asin,
    sum(drrf.quantity) refund_quantity,
    sum(abs(drrf.refund)) total_refunds
from rs_dw.date_range_report_fina drrf
left join (select distinct asin, seller_sku msku, variation_asin, market_id from e_rsjc.e_sale_selling) ess on drrf.msku =ess.msku and drrf.market_id=ess.market_id
where `type` = 'Refund' and sale_platform in ('AMAZON', 'WAYFAIR')
    and purchase_date_utc between 
    date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), INTERVAL 183 day) 
    and date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), INTERVAL 1 day) 
group by msku -- , asin, variation_asin
-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
	toDateTime(substring('{{ interval_start_datetime }}', 1, 19)) snapshot_day,
	str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d') report_date,
	ifnull(reviews.asin, sales.asin) asin,
	ifnull(reviews.parent_asin, sales.parent_asin) parent_asin,
	review_rating.average_star average_star,
	review_rating.total_star total_star,
	review_rating.review_quantity review_quantity,
	review_rating.rating_quantity rating_quantity,
	ifnull(reviews.msku, sales.msku) msku,
	asin_mapping.spu spu,
	asin_mapping.products_id pid,
	asin_mapping.products_name product_name,
	asin_mapping.first_level_category_name category_level1,
	asin_mapping.secondary_category_name category_level2,
	sales.sale_quantity sale_quantity,
	sales.max_item_price max_item_price,
	sales.min_item_price min_item_price,
	sales.avg_item_price avg_item_price,
	sales.total_sales total_sales,
	sales.sale_days sale_days,
	sales_hy.sale_quantity sale_quantity_half_year,
	sales_hy.max_item_price max_item_price_half_year,
	sales_hy.min_item_price min_item_price_half_year,
	sales_hy.avg_item_price avg_item_price_half_year,
	sales_hy.total_sales total_sales_half_year,
	sales_hy.sale_days sale_days_half_year,
	sale_quantity_half_year/182 avg_sale_quantity_per_day,
	refund.refund_quantity refund_quantity,
	refund.order_quantity refund_order_quantity,
	ifnull(refund_quantity / sale_quantity,0) refund_ratio,
	refund_hy.refund_quantity refund_quantity_half_year,
	refund_hy.order_quantity refund_order_quantity_half_year,
	ifnull(refund_quantity_half_year / sale_quantity_half_year,0) refund_ratio_half_year,
	refund_fina.refund_quantity refund_quantity_fina,
	toDecimal128(refund_fina.total_refunds, 8) total_refunds_fina,
	ifnull(total_refunds_fina / total_sales, 0) refund_ratio_fina,
	refund_fina_hy.refund_quantity refund_quantity_fina_half_year,
	toDecimal128(refund_fina_hy.total_refunds, 8) total_refunds_fina_half_year,
	ifnull(total_refunds_fina_half_year / total_sales_half_year,0) refund_ratio_fina_half_year,
	reviews.negative_reviews negative_reviews,
	reviews.total_reviews total_reviews,
	reviews.neg_review_ratio neg_review_ratio,
	reviews_hy.negative_reviews negative_reviews_half_year,
	reviews_hy.total_reviews total_reviews_half_year,
	reviews_hy.neg_review_ratio neg_review_ratio_half_year,
	if(ess.listing_date='1970-01-01 00:00:00', null, ess.listing_date) listing_date ,
	epm.maturity maturity
from {{ df_5 }} reviews
full outer join
{{ df_1 }} sales
on sales.msku = reviews.msku -- and sales.asin=reviews.asin
left join {{ df_3 }} refund
on sales.msku=refund.msku --and sales.asin=refund.asin
left join {{ df_2 }} sales_hy
on sales.msku=sales_hy.msku
left join {{ df_4 }} refund_hy
on sales.msku=refund_hy.msku
left join {{ df_6 }} reviews_hy
on reviews.msku=reviews_hy.msku
left join {{df_7 }} review_rating
on parent_asin = review_rating.parent_asin
left join {{ df_8 }} refund_fina
on sales.msku=refund_fina.msku
left join {{ df_9 }} refund_fina_hy
on sales.msku=refund_fina_hy.msku
left join (
	select seller_sku msku, min(add_date) listing_date from e_rsjc.e_sale_selling group by msku 
) ess
on reviews.msku=ess.msku
left join (
	SELECT DISTINCT
	    --ess.asin,
	    epm.msku as msku,
	    --variation_asin,
	    --seller_sku,
	    --multiIf(ess.state = 0, '在售', ess.state = 1, '无用', ess.state = 2, '停售', ess.state = 3, '不完整', ess.state = 4, '删除', NULL) AS state,
	    epm.products_id AS products_id,
	    epm.spu AS spu,
	    epm.first_level_category_name,
	    epm.secondary_category_name,
	    epm.products_name,
	    epm.products_org
	FROM rs_dw.e_products_mapping epm 
	left join e_rsjc.e_sale_selling ess
	ON ess.seller_sku = epm.msku
	--WHERE ess.state != 4 -- and epm.msku='1061110325A+1061110335-WF'
	--and msku='1061110325A+1061110335-WF'
) asin_mapping
on msku=asin_mapping.msku -- and reviews.asin=asin_mapping.asin
left join (select distinct spu, maturity from rs_ods.e_product_maturity) epm
on asin_mapping.spu=epm.spu
--where asin = 'B0CBBSBX75'
--where asin='B0BRV7N74F'
--where msku='1061110325A+1061110335-WF'
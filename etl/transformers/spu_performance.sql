-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
	review_rating.average_star average_star,
	review_rating.total_star total_star,
	review_rating.review_quantity review_quantity,
	review_rating.rating_quantity rating_quantity,
    spu_stats.*
from 
(
	select 
		--snapshot_day,
		report_date,
		spu,
		any(product_name) product_name,
		category_level1,
		category_level2,
		sum(sale_quantity) sale_quantity,
		max(max_item_price) max_item_price,
		min(min_item_price) min_item_price,
		avg(avg_item_price) avg_item_price,
		sum(total_sales) total_sales,
		sum(sale_quantity_half_year) sale_quantity_half_year,
		max(max_item_price_half_year) max_item_price_half_year,
		min(min_item_price_half_year) min_item_price_half_year,
		avg(avg_item_price_half_year) avg_item_price_half_year,
		sum(total_sales_half_year) total_sales_half_year,
	--	sum(avg_sale_quantity_perday) avg_sale_quantity_per_day,
		sale_quantity_half_year / 182 avg_sale_quantity_per_day,
		sum(refund_quantity) refund_quantity,
		refund_quantity / sale_quantity refund_ratio,
		sum(refund_quantity_half_year) refund_quantity_half_year,
		refund_quantity_half_year / sale_quantity_half_year refund_ratio_half_year,
		sum(refund_quantity_fina) refund_quantity_fina,
		sum(total_refunds_fina) total_refunds_fina,
		ifnull(total_refunds_fina / total_sales,0) refund_ratio_fina,
		sum(refund_quantity_fina_half_year) refund_quantity_fina_half_year,
		sum(total_refunds_fina_half_year) total_refunds_fina_half_year,
		ifnull(total_refunds_fina_half_year / total_sales_half_year,0) refund_ratio_fina_half_year,
		sum(negative_reviews) negative_reviews,
		sum(total_reviews) total_reviews,
		negative_reviews / total_reviews neg_review_ratio,
		sum(negative_reviews_half_year) negative_reviews_half_year,
		sum(total_reviews_half_year) total_reviews_half_year,
		negative_reviews_half_year / total_reviews_half_year neg_review_ratio_half_year,
		min(listing_date) listing_date,
		any(maturity) maturity
	from rs_dw.crm_asin_performance scap
	group by report_date, spu, category_level1, category_level2
) spu_stats
left join (
	select 
	report_date, 
	spu,
	sum(total_star) total_star,
	sum(rating_quantity) rating_quantity,
	sum(review_quantity) review_quantity,
	if(rating_quantity>0, total_star / rating_quantity, NULL) as average_star
from (
		select * from (
			select 
				report_date ,
				spu,
				parent_asin ,
				average_star ,
				total_star,
				review_quantity ,
				rating_quantity,
				ROW_NUMBER() over(PARTITION by spu, parent_asin) rn
			from rs_dw.crm_asin_performance 
			--where spu='SSB015'
		) a where rn =1 --and spu='SSB015'
	) scap
	-- where rn=1 
	group by report_date, spu
 ) review_rating
on spu_stats.spu = review_rating.spu
--where spu='SSB015'
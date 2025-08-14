-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
    review_rating.average_star average_star,
	review_rating.total_star total_star,
	review_rating.review_quantity review_quantity,
	review_rating.rating_quantity rating_quantity,
    asin_stats.*
from 
(
    select
    any(snapshot_day) snapshot_day,
    any(report_date) report_date,
    asin,
    parent_asin,
    spu,
    pid,
    any(product_name) product_name,
    any(category_level1) category_level1,
    any(category_level2) category_level2,
    sum(sale_quantity) sale_quantity,
    max(max_item_price) max_item_price,
    min(min_item_price) min_item_price,
    avg(avg_item_price) avg_item_price,
    sum(total_sales) total_sales,
    max(sale_days) sale_days,
    sum(sale_quantity_half_year) sale_quantity_half_year,
    max(max_item_price_half_year) max_item_price_half_year,
    min(min_item_price_half_year) min_item_price_half_year,
    avg(avg_item_price_half_year) avg_item_price_half_year,
    sum(total_sales_half_year) total_sales_half_year,
    max(sale_days_half_year) sale_days_half_year,
    sale_quantity_half_year/182 avg_sale_quantity_per_day,
    sum(refund_quantity) refund_quantity,
    sum(refund_order_quantity) refund_order_quantity,
    ifnull(refund_quantity / sale_quantity,0) refund_ratio,
    sum(refund_quantity_half_year) refund_quantity_half_year,
    sum(refund_order_quantity_half_year) refund_order_quantity_half_year,
    ifnull(refund_quantity_half_year / sale_quantity_half_year,0) refund_ratio_half_year,
    sum(refund_quantity_fina) refund_quantity_fina,
    sum(total_refunds_fina) total_refunds_fina,
    ifnull(total_refunds_fina / total_sales,0) refund_ratio_fina,
    sum(refund_quantity_fina_half_year) refund_quantity_fina_half_year,
    sum(total_refunds_fina_half_year) total_refunds_fina_half_year,
    ifnull(total_refunds_fina_half_year / total_sales_half_year,0) refund_ratio_fina_half_year,
    sum(negative_reviews) negative_reviews,
    sum(total_reviews) total_reviews,
    ifnull(negative_reviews/total_reviews, 0) neg_review_ratio,
    sum(negative_reviews_half_year) negative_reviews_half_year,
    sum(total_reviews_half_year) total_reviews_half_year,
    ifnull(negative_reviews_half_year/total_reviews_half_year ,0) neg_review_ratio_half_year,
    min(listing_date) listing_date,
    any(maturity) maturity
from {{ df_1 }}
group by spu, pid, asin, parent_asin
) asin_stats
left join {{ df_2 }} review_rating
on asin_stats.parent_asin = review_rating.parent_asin
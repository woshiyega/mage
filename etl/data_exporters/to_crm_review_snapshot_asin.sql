-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.snapshot_crm_reviews_stats_asin 
(
	snapshot_day, 
    platform,
    record_date, 
    parent_asin, 
    asin_type, 
    average_star, 
    review_quantity, 
    rating_quantity
)
select 
    snapshot_day, 
    platform,
    record_date, 
    parent_asin, 
    asin_type, 
    average_star,
    review_quantity, 
    rating_quantity 
from {{ df_1 }};

optimize table rs_dw.snapshot_crm_reviews_stats_asin;
-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.snapshot_crm_reviews_stats_spu
(
	snapshot_day, 
    platform,
    SPU, 
    avg_star, 
    average_star, 
    review_quantity, 
    rating_quantity,
    total_star
)
select 
    snapshot_day, 
    platform,
    SPU, 
    toString(avg_star), 
    toString(average_star), 
    review_quantity, 
    rating_quantity,
    toString(total_star)
from {{ df_1 }};

optimize table rs_dw.snapshot_crm_reviews_stats_spu;
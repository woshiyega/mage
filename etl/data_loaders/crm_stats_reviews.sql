-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
    -- toYYYYMM(reviews.review_date) ym, 
    asin,
    parent_asin,
    msku,
    sum(a.star_final <=3) negative_reviews,
    count(1) total_reviews,
    negative_reviews/total_reviews neg_review_ratio
from (
    select asin, parent_asin, msku, review_id, review_date, star_final, row_number() over(partition by review_id order by msku desc) rn from rs_dw.crm_customer_feedback_review reviews where feedback_type='REVIEWS'
) a 
where a.rn=1 -- and review_date between date_sub(toDate('2025-01-20'), interval 180 day)  and '2025-01-20'
and asin is not NULL
--	and msku='1061110325A+1061110335-WF'
group by asin, parent_asin, msku
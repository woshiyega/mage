-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.crm_review_media_storage_skipped_reviews(
   platform,
   review_id,
   failure_count,
   update_date 
)
select platform, review_id, fc.failure_count+1 failure_count, now() update_date 
from {{ df_1 }} st 
left join (
    select platform, review_id, failure_count from rs_dw.crm_review_media_storage_skipped_reviews
) fc
on st.platform=fc.platform and st.review_id=fc.review_id
where review_id not in (select review_id from {{ df_2 }})

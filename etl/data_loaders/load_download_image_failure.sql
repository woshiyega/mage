-- Docs: https://docs.mage.ai/guides/sql-blocks
select review_id from rs_dw.crm_review_media_storage_skipped_reviews
where failure_count>3;
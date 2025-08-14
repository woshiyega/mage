-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
    'WAYFAIR' as platform, _id as id, 
    customer_feebdack_id review_id, 
    `class` category,
    '' category_name,
    '' asin,
    '' listing_name,
    '' product,
    '' product_name,
    '' uname, 
    '' title, 
    comment as content, 
    review_rating as star, 
    review_rating as star_final, 
    comment_date review_date, 
    update_time update_date from rs_dw.crm_customer_feedback_wayfair_jdy cfwj
where cfwj.customer_feebdack_id not in (select review_id from {{ df_1 }}) -- and update_time >= DATE_SUB(STR_TO_DATE(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), INTERVAL 1 DAY)
order by comment_date desc  limit 2000
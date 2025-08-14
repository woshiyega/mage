-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
    'AMAZON' as platform, 
    cast(esr.id as char) id, 
    esr.review_id, 
    esr.category,
    '' category_name,
    esr.asin asin,
    esr.product product,
    uname, 
    title, 
    content, 
    star, 
    star_final, 
    review_date, 
    update_date from e_rsjc.e_sale_review esr
where id not in (select id from {{ df_1 }}) and update_date >= DATE_SUB(STR_TO_DATE(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), INTERVAL 1 DAY)
order by review_date desc
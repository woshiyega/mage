-- Docs: https://docs.mage.ai/guides/sql-blocks
select 
    platform, 
    id, 
    review_id, 
    category,
    '' category_name,
    esr.asin asin,
    ess.crawl_title listing_name,
    esr.product product,
    epm.products_name product_name,
    uname, 
    title, 
    content, 
    star, 
    star_final, 
    review_date, 
    update_date 
from {{ df_1 }} esr
    left join {{ df_2 }} ess on esr.asin=ess.asin
    left join {{ df_3 }} epm on esr.product = epm.products_id 
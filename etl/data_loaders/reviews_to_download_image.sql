-- Docs: https://docs.mage.ai/guides/sql-blocks
select distinct
    'AMAZON' platform, esr.review_id review_id, esr.category category, '' category_name, esr.asin asin, esr.product product, epm.products_name product_name,
    media, star, star_final, review_date, update_date 
from e_rsjc.e_sale_review esr 
    left join {{ df_2 }} epm on esr.product=epm.products_id
where media!='' and esr.review_id not in (select review_id from {{ df_1 }})
    and esr.review_id not in (select review_id from {{ df_3 }})
    -- esr.review_id = 'RQ5F9E6OISTGV'
order by review_date asc limit 200
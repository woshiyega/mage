-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.crm_review_media_storage
(
    platform,
    review_id,
    media_id,
    category,
    category_name,
    asin,
    product,
    product_name,
    media_url,
    media_type,
    thumbnail,
    path,
    star,
    star_final,
    review_date,
    update_date,
    _version,
    is_deleted
)
select 
    platform,
    review_id,
    media_id,
    category,
    category_name,
    asin,
    product,
    product_name,
    media_url,
    media_type,
    thumbnail,
    path,
    star,
    star_final,
    review_date,
    update_date,
    (toUnixTimestamp(now()) * 1000000000) + toUnixTimestamp(update_date) version,
    0 
from {{ df_1 }};

optimize table rs_dw.crm_review_media_storage;
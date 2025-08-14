-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_dw.crm_ticket_translation(
    id,
    ticket_number,
    ticket_session_id,
    asin,
    msku,
    product_name,
    origin_shop_id,
    platform,
    category,
    title,
    title_translate,
    content,
    content_translate,
    create_time,
    update_time,
    _version,
    is_deleted
)select 
id,
ticket_number,
ticket_session_id,
asin,
msku,
product_name,
origin_shop_id,
platform, --platform_code,
category, --category_code,
title,
title_translate, --title_trans,
content,
content_translate, --content_trans,
create_time,
update_time,
(toUnixTimestamp(now()) * 1000000000) + toUnixTimestamp(update_time),
0
from {{ df_1 }} ; -- where content_translate !='';

optimize table rs_dw.crm_ticket_translation;

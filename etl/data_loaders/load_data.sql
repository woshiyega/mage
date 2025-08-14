-- Docs: https://docs.mage.ai/guides/sql-blocks
select ectm.id,ectsl.product_name product_name,ticket_session_id,ticket_number,msku,subject,content,origin_shop_id,update_time,asin,category_code,platform_code,ectm.create_time 
from e_rsjc.e_crm_ticket_message ectm
left join e_rsjc.e_crm_ticket_session_listing ectsl on  ectm.ticket_session_id =ectsl.ticket_session_id 
where ectm.id not in (select id from rs_dw.crm_ticket_translation) 
limit 5 -- 150
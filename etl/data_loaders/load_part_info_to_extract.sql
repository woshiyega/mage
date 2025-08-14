-- Docs: https://docs.mage.ai/guides/sql-blocks
select * 
from rs_ods.order_accessories_upload 
where 
order_id not in (select order_id from rs_dw.order_accessories_part_info)
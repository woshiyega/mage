-- Docs: https://docs.mage.ai/guides/sql-blocks
select fid, 
market_id, 
order_id, 
sum(price) price, 
sum(usd_price) usd_price 
from e_rsjc.e_sale_order_fee_refund final where order_id in {{ df_1 }} group by fid, market_id, order_id
-- Docs: https://docs.mage.ai/guides/sql-blocks
select distinct oi.order_id from (
SELECT customer_order_id ord FROM e_walmart.operation_order final 
WHERE update_time BETWEEN date_sub(toDateTime(substring('{{ interval_start_datetime }}', 1, 10)), {{ date_look_back }})
    and substring('{{ interval_end_datetime }}', 1, 10) 

) oi
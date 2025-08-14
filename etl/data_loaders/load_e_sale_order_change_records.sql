-- Docs: https://docs.mage.ai/guides/sql-blocks
--select date_sub(toDateTime(substring('{{ interval_start_datetime }}', 1, 10)), {{ date_look_back }})
SELECT order_id FROM e_rsjc.e_sale_order final 
WHERE update_date BETWEEN date_sub(toDateTime(substring('{{ interval_start_datetime }}', 1, 10)), {{ date_look_back }})
    and substring('{{ interval_end_datetime }}', 1, 10) 


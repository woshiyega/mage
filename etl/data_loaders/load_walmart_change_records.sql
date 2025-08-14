-- Docs: https://docs.mage.ai/guides/sql-blocks
select distinct oi.order_id from (
    SELECT oo.purchase_order_id order_id FROM e_walmart.operation_order oo 
    WHERE oo.update_time BETWEEN date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), {{ date_look_back }})
        and substring('{{ interval_end_datetime }}', 1, 10) 
    union all
    SELECT oo.purchase_order_id order_id from e_walmart.operation_order_line ool
    left join e_walmart.operation_order oo on fid=oo.id
    where ool.update_time BETWEEN date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), {{ date_look_back }})
        and substring('{{ interval_end_datetime }}', 1, 10) 
    union all
    SELECT oo.customer_order_id order_id from e_walmart.operation_order_return_line oorl 
    left join e_walmart.operation_order oo on fid=oo.id
    where oorl.update_time BETWEEN date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), {{ date_look_back }})
        and substring('{{ interval_end_datetime }}', 1, 10) 
    union all
    SELECT order_id from {{ df_1 }} where source_channel = 'WALMART'
    union all
    SELECT customer_order_id order_id from {{ df_2 }}
) oi
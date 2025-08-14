-- Docs: https://docs.mage.ai/guides/sql-blocks
select distinct oi.order_id from (
SELECT order_id FROM e_rsjc.e_sale_order final 
WHERE update_date BETWEEN date_sub(toDateTime(substring('{{ interval_start_datetime }}', 1, 10)), {{ date_look_back }})
    and substring('{{ interval_end_datetime }}', 1, 10) 
union all
SELECT order_id from e_rsjc.e_sale_order_item final
left join e_rsjc.e_sale_order eso on fid=eso.id
where update_time BETWEEN date_sub(toDateTime(substring('{{ interval_start_datetime }}', 1, 10)), {{ date_look_back }})
    and substring('{{ interval_end_datetime }}', 1, 10) 
union all
SELECT source_code order_id from e_rsjc.oms_fo_order final
where update_time BETWEEN date_sub(toDateTime(substring('{{ interval_start_datetime }}', 1, 10)), {{ date_look_back }})
    and substring('{{ interval_end_datetime }}', 1, 10) 
union all
SELECT source_code order_id from e_rsjc.oms_so_order final
where update_time BETWEEN date_sub(toDateTime(substring('{{ interval_start_datetime }}', 1, 10)), {{ date_look_back }})
    and substring('{{ interval_end_datetime }}', 1, 10) 
union all
SELECT ofo.source_code order_id from e_rsjc.oms_fo_order_logistics_info final
left join (select order_code order_code_r, source_code from e_rsjc.oms_fo_order final) ofo on order_code=ofo.order_code_r
where update_time BETWEEN date_sub(toDateTime(substring('{{ interval_start_datetime }}', 1, 10)), {{ date_look_back }})
    and substring('{{ interval_end_datetime }}', 1, 10) 
union all
SELECT ofo.source_code order_id from e_rsjc.oms_fo_order_detail final
left join (select order_code order_code_r, source_code from e_rsjc.oms_fo_order final) ofo on order_code=ofo.order_code_r
where update_time BETWEEN date_sub(toDateTime(substring('{{ interval_start_datetime }}', 1, 10)), {{ date_look_back }})
    and substring('{{ interval_end_datetime }}', 1, 10) 
) oi
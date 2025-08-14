-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT order_id from e_rsjc.e_sale_order_item final
left join e_rsjc.e_sale_order eso on fid=eso.id
where update_time BETWEEN date_sub(toDateTime(substring('{{ interval_start_datetime }}', 1, 10)), {{ date_look_back }})
    and substring('{{ interval_end_datetime }}', 1, 10) 
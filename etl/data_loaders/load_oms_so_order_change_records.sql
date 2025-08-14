-- Docs: https://docs.mage.ai/guides/sql-blocks
SELECT source_code order_id from e_rsjc.oms_so_order final
where update_time BETWEEN date_sub(toDateTime(substring('{{ interval_start_datetime }}', 1, 10)), {{ date_look_back }})
    and substring('{{ interval_end_datetime }}', 1, 10) 
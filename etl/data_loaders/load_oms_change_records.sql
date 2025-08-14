-- Docs: https://docs.mage.ai/guides/sql-blocks

select distinct source_code order_id, source_channel from rs_ods.oms_order_delivery_v ood
WHERE update_time BETWEEN date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), {{ date_look_back }})
       and substring('{{ interval_end_datetime }}', 1, 10) 
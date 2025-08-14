-- Docs: https://docs.mage.ai/guides/sql-blocks
select distinct oi.order_id from (
    SELECT if(oi.platform_id IN ('SHOPIFY', 'SHOPLINE', 'TEAPPLIX'), oi.platform_order_number, oi.platform_order_id) order_id FROM e_multiplatform.order_info oi 
    WHERE oi.UPDATED_TIME BETWEEN date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), {{ date_look_back }})
        and substring('{{ interval_end_datetime }}', 1, 10) 
    union all
    SELECT if(oi.platform_id IN ('SHOPIFY', 'SHOPLINE', 'TEAPPLIX'), oi.platform_order_number, oi.platform_order_id) order_id from e_multiplatform.order_line_info oli 
    left join e_multiplatform.order_info oi on oi.id=oli.order_id
    where oli.UPDATED_TIME BETWEEN date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), {{ date_look_back }})
        and substring('{{ interval_end_datetime }}', 1, 10) 
    union all
    SELECT order_id from {{ df_1 }} where source_channel not in ('AMAZON', 'WALMART')
    union all
    SELECT order_id from {{ df_2 }}
    union all
    SELECT order_id from {{ df_3 }}
) oi
-- Docs: https://docs.mage.ai/guides/sql-blocks
select distinct oi.order_id order_id from (
   SELECT order_id FROM e_rsjc.e_sale_order 
   WHERE update_date BETWEEN date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), {{ date_look_back }})
       and substring('{{ interval_end_datetime }}', 1, 10) 
   union all
   SELECT order_id from e_rsjc.e_sale_order_item
   left join e_rsjc.e_sale_order eso on fid=eso.id
   where update_time BETWEEN date_sub(str_to_date(substring('{{ interval_start_datetime }}', 1, 10), '%Y-%m-%d'), {{ date_look_back }})
       and substring('{{ interval_end_datetime }}', 1, 10) 
   union all
   SELECT order_id from {{ df_1 }} where source_channel = 'AMAZON'
) oi
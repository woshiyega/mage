-- Docs: https://docs.mage.ai/guides/sql-blocks
select distinct promotion_id, promotion_type_name from e_rsjc.e_sale_order_promotion final
left join (select id, promotion_type promotion_type_name from rs_ods.e_sale_promotion_type_extra final) espte on promotion_type=espte.id
where promotion_id in (select distinct promotion_id from {{ df_1 }})
-- Docs: https://docs.mage.ai/guides/sql-blocks
select
epp.spu spu,
epp.spu_name spu_name,
epg.grade grade,
epm.maturity maturity,
epp.update_time  update_time
from {{ df_1 }} epp
left join rs_dw.e_product_grade epg 
on epp.spu=epg.spu
left join rs_dw.e_product_maturity epm 
on epp.spu=epm.spu;
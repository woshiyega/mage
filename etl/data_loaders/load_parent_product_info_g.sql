-- Docs: https://docs.mage.ai/guides/sql-blocks
select
epp.code spu,
epp.name spu_name,
epp.last_date  update_time
from e_rsjc.e_parent_product epp
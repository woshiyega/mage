-- Docs: https://docs.mage.ai/guides/sql-blocks
with spu_lc as (
select 
	SPU, current_stage, current_stage_name, ROW_NUMBER() OVER (PARTITION by SPU ORDER BY diff_weeks_spu desc) rn
from rs_ads.product_lifecycle_spu_label 
)
select SPU, current_stage, current_stage_name from spu_lc where rn=1
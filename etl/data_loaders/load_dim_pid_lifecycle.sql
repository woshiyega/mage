-- Docs: https://docs.mage.ai/guides/sql-blocks
with pid_lc as (
select 
	PID, current_stage, current_stage_name, ROW_NUMBER() OVER (PARTITION by PID ORDER BY diff_weeks_goods desc) rn
from rs_ads.product_lifecycle_pid_label 
)
select PID, current_stage, current_stage_name from pid_lc where rn=1
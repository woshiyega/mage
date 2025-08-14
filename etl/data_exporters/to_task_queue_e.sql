-- Docs: https://docs.mage.ai/guides/sql-blocks
replace into rs_dw.task_exec_queue (pipeline_uuid, _status, execution_date, event, context)
 select pipeline_uuid, _status, execution_date, event, context from {{ df_1 }}
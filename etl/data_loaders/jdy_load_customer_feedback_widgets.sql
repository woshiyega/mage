-- Docs: https://docs.mage.ai/guides/sql-blocks
select widgetName, label, type from api_jdy.app_entry_widgets jaew -- where jaew.entry_id in (select entry_id from {{ df_1 }})
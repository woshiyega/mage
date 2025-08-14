-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into rs_ods.metadata_refund_invoice_upload
select 
 'Weekly_price_report/wayfair/Pricing_export_cost_stack_report_July2024_08-30-2024_08-12-55.xlsx',
 now(),
 'initial',
 toUnixTimestamp(now()) FROM {{ df_1 }}
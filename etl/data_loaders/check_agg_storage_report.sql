-- Docs: https://docs.mage.ai/guides/sql-blocks
select date_diff('day',max(`所属日期`),today()) AS diff FROM rs_dw.agg_storage_report ow
-- Docs: https://docs.mage.ai/guides/sql-blocks
select date_diff('day',max(snapshot),today()) AS diff FROM rs_dw.agg_dw_storage ow;
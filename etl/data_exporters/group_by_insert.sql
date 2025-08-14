-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into table rs_ods.refund_invoice_temu_agg
select order_id
, max(refund_date) as refund_date
, sum(refund_amount) as refund_amount
, now()
from rs_ods.refund_invoice_temu_upload
group by order_id
;

optimize table refund_invoice_temu_agg;
-- Docs: https://docs.mage.ai/guides/sql-blocks
select A as order_id
, D as refund_date
, toString(abs(toDecimal64(E,2))) as refund_amount
, now() as _version
from {{ df_1 }}
;
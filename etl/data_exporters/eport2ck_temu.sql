-- Docs: https://docs.mage.ai/guides/sql-blocks
select A as order_id
, B as order_type
, substr(D,1,19) as refund_date
, toString(toDecimal64(E,2)) as refund_amount
, toUnixTimestamp(now()) as _version
, 0 as is_deleted
from {{ df_1 }}
;
-- Docs: https://docs.mage.ai/guides/sql-blocks
select po,invoice_date,payment_amount,msku,toUnixTimestamp(now()),0
from {{ df_1 }};
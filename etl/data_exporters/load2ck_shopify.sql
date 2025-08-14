-- Docs: https://docs.mage.ai/guides/sql-blocks
select transaction_date,type,order,card_brand,card_source,payout_status,payout_date
,available_on,amount,fee,net,checkout,payment_method_name,presentment_amount,presentment_currency
,currency,toUnixTimestamp(now()),0 from {{ df_1 }};
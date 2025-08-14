-- Docs: https://docs.mage.ai/guides/sql-blocks
select statement_date
, order_id
, toString(customer_refund) customer_refund
, toString(platform_discounts_refund) platform_discounts_refund
, toString(sales_tax_refund) sales_tax_refund
, toString(retail_delivery_fee_refund) retail_delivery_fee_refund
, toUnixTimestamp(now())
, 0 
from {{ df_1 }} 
where customer_refund != '0' or platform_discounts_refund != '0' 
or sales_tax_refund != '0' or retail_delivery_fee_refund != '0'
;
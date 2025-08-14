-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into metadata_refund_invoice_upload (
    file_name,
    last_modified,
    status,
    _version
)   select 
    file_name,
    last_modified,
    'initial',
    toUnixTimestamp(now())
 from {{ df_1 }};

 optimize table metadata_refund_invoice_upload;-- Docs: https://docs.mage.ai/guides/sql-blocks

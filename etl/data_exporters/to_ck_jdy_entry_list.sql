-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate api_jdy.app_entry_list;
insert into api_jdy.app_entry_list(
    app_id,
    app_name,
    entry_id,
    name,
    _version,
    is_deleted
) select app_id, app_name, entry_id, name, (toUnixTimestamp(now()) * 1000000000), 0 from {{ df_1 }};

optimize table api_jdy.app_entry_list;
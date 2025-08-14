-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into api_jdy.app_list(
    app_id, name, _version, is_deleted
) select app_id, name, (toUnixTimestamp(now()) * 1000000000), 0 from {{ df_1 }};

optimize table api_jdy.app_list;
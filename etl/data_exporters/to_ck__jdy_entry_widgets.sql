-- Docs: https://docs.mage.ai/guides/sql-blocks
truncate table api_jdy.app_entry_widgets;
insert into api_jdy.app_entry_widgets(
    `name`,
	`widgetName`,
	`label`,
	`type`,
    `items`,
    `app_id`,
    `app_name`,
    `entry_id`,
    `entry_name`,
    _version,
    is_deleted
) select `name`, `widgetName`, `label`, `type`, `items`, `app_id`, `app_name`, `entry_id`, `entry_name`, (toUnixTimestamp(now()) * 1000000000), 0 from {{ df_1 }};


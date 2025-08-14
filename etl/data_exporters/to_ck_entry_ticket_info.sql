-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into api_jdy.ticket_info(
    `_id`,
	`creator`,
	`updater`,
	`deleter`,
	`create_time`,
	`update_time`,
	`delete_time`,
    ticket_id ,
	part_number ,
	responbile_department,
    `app_id`,
	`entry_id`,
    `_version`,
    `is_deleted`
)   select 
    `_id`,
	`creator`,
	`updater`,
	`deleter`,
	`createtime`,
	`updatetime`,
	`deletetime`,
    ticket_id ,
	part_number ,
	responbile_department,
    `appid`,
	`entryid`,
    (toUnixTimestamp(now()) * 1000000000), 
    0
from {{ df_1 }};

optimize table api_jdy.ticket_info;
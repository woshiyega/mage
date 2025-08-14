-- Docs: https://docs.mage.ai/guides/sql-blocks
insert into api_jdy.customer_feedback_tag_en2cn(
    `_id`,
	`creator`,
	`updater`,
	`deleter`,
	`create_time`,
	`update_time`,
	`delete_time`,
	`english`,
	`chinese`,
	`app_id`,
	`entry_id`,
	`_version`,
    `is_deleted`
) select 
    `_id`,
	`creator`,
	`updater`,
	`deleter`,
	`createtime`,
	`updatetime`,
	`deletetime`,
	`english`,
	`chinese`,
	`appid`,
	`entryid`,
    (toUnixTimestamp(now()) * 1000000000) + toUnixTimestamp(updatetime), 
    0
from {{ df_1 }};

optimize table api_jdy.customer_feedback_tag_en2cn;
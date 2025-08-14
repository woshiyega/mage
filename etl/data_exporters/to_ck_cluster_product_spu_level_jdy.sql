INSERT INTO rs_ods.products_spu_level_jdy (
    _id_x,
    _id_y,
    creator,
    updater,
    deleter,
    create_time,
    update_time,
    delete_time,
    `update`,
    flowstate,
    update_person,
    product_spu,
    style_level,
    project_leader,
    notes,
    appid,
    entryid,
    _version,
    is_deleted
)
SELECT
    _id_x,
    _id_y,
    creator,
    updater,
    deleter,
    if(isNull(createtime), NULL, toTimeZone(createtime, 'Asia/Shanghai')) AS create_time,
    if(isNull(updatetime), NULL, toTimeZone(updatetime, 'Asia/Shanghai')) AS update_time,
    if(isNull(deletetime), NULL, toTimeZone(deletetime, 'Asia/Shanghai')) AS delete_time,
    if(isNull(`update`), NULL, toTimeZone(`update`, 'Asia/Shanghai')) AS `update`,
    flowstate,
    update_person,
    product_spu,
    style_level,
    project_leader,
    notes,
    appid,
    entryid,
    toUnixTimestamp(now()) * 1000000000 AS _version,
    0 AS is_deleted
FROM {{ df_1 }};

OPTIMIZE TABLE rs_ods.products_spu_level_jdy;
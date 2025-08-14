insert into rs_ods.logistics_foxridge_xiegui_fee (
    date_key,
    container,
    location,
    unit,
    store_id
)   select 
    `DATE`,
    `CONTAINER`,
    `LOCATION`,
    `UNIT`,
    `store_id`
 from {{ df_1 }};

optimize table rs_ods.logistics_foxridge_xiegui_fee;
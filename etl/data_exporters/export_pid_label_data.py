import numpy as np
import pandas as pd

from clickhouse_driver import Client

if 'data_exporter' not in globals():
    from mage_ai.data_preparation.decorators import data_exporter

client = Client(
        host='192.168.31.61',
        #port=18123,
        port=19000,
        user='ads',
        password='ads@rsjc1234',
        #database='rs_dw'
        )

@data_exporter
def export_data(data, *args, **kwargs):
    """
    Exports data to some source.

    Args:
        data: The output from the upstream parent block
        args: The output from any additional upstream blocks (if applicable)

    Output (optional):
        Optionally return any object and it'll be logged and
        displayed when inspecting the block run.
    """
    # Specify your data exporting logic here
    # query = """
    #     CREATE TABLE IF NOT EXISTS rs_ads.product_lifecycle_pid_label_detail_data
    #     (
    #     `SPU`                    String,
    #     `PID`           String,
    #     `pid_name`                   Nullable(String),
    #     `lifecycle_type`        Nullable(String),
    #     `add_date_goods`       Nullable(String),
    #     `diff_weeks_goods`        Int64,
    #     `start_date`           Nullable(String),
    #     `end_date`            Nullable(String),
    #     `quantity`            Nullable(Float64),
    #     `item_price`          Nullable(Float64),
    #     `sessions`            Nullable(Float64),
    #     `inventory_quantity_oversea_platform`  Nullable(Float64),
    #     `average_star`        Nullable(Float64),
    #     `aCoAS`                 Nullable(Float64),
    #     `ROAS`                  Nullable(Float64),
    #     `CTR`                   Nullable(Float64),
    #     `CPC`                   Nullable(Float64),
    #     `CVR`                   Nullable(Float64),
    #     `CPA`                   Nullable(Float64),
    #     `cvr_session`           Nullable(Float64),
    #     `label`                  Nullable(String),
    #     `label_y`                 Nullable(Int64),
    #     `smooth_quantity`    Nullable(Float64),
    #     `smooth_price`        Nullable(Float64),
    #     `promotion_flag`      Nullable(Float64),
    #     `products_marketing_manager` Nullable(String),
    #     `spu_status`          Nullable(String)
    #     ) ENGINE = ReplacingMergeTree()
    #     PRIMARY KEY (`SPU`, `PID`,`diff_weeks_goods`)
    #     ORDER BY (`SPU`,`PID`,`diff_weeks_goods`)
    #     SETTINGS index_granularity=8192;
    # """        

    # client.execute(query)
    # print('Create Table OK')

    # query = "TRUNCATE TABLE rs_ads.product_lifecycle_pid_label_detail_data;"
    # client.execute(query)
    # print('Truncate Table OK')

    # df_itemid_label_rule_human_v2 = data
    # client.execute('INSERT INTO rs_ads.product_lifecycle_pid_label_detail_data VALUES', 
    #                df_itemid_label_rule_human_v2.values.tolist())
    # print('Write Table OK')

    # query = """
    #     CREATE VIEW IF NOT EXISTS rs_ads.product_lifecycle_pid_label
    #     AS
    #     SELECT * FROM rs_ads.product_lifecycle_pid_label_detail_data;
    # """ 
    # client.execute(query)
    # print('Create View OK')

    query = """
        CREATE TABLE IF NOT EXISTS rs_ads.product_lifecycle_pid_label
        (
        `SPU`                    String,
        `PID`           String,
        `pid_name`                   Nullable(String),
        `lifecycle_type`        Nullable(String),
        `add_date_goods`       Nullable(String),
        `diff_weeks_goods`        Int64,
        `start_date`           Nullable(String),
        `end_date`            Nullable(String),
        `quantity`            Nullable(Float64),
        `item_price`          Nullable(Float64),
        `sessions`            Nullable(Float64),
        `inventory_quantity_oversea_platform`  Nullable(Float64),
        `average_star`        Nullable(Float64),
        `aCoAS`                 Nullable(Float64),
        `ROAS`                  Nullable(Float64),
        `CTR`                   Nullable(Float64),
        `CPC`                   Nullable(Float64),
        `CVR`                   Nullable(Float64),
        `CPA`                   Nullable(Float64),
        `cvr_session`           Nullable(Float64),
        `len`                   Nullable(Float64),
        `label`                  Nullable(String),
        `label_y`                 Nullable(Int64),
        `smooth_quantity`    Nullable(Float64),
        `smooth_price`        Nullable(Float64),
        `promotion_flag`      Nullable(Float64),
        `current_stage`       Nullable(Int64),
        `current_stage_name`  Nullable(String),
        `products_marketing_manager` Nullable(String),
        `spu_status`          Nullable(String)
        ) ENGINE = ReplacingMergeTree()
        PRIMARY KEY (`SPU`, `PID`,`diff_weeks_goods`)
        ORDER BY (`SPU`,`PID`,`diff_weeks_goods`)
        SETTINGS index_granularity=8192;
    """        
    client.execute(query)
    print('Create Table OK: ', query)

    query = "TRUNCATE TABLE rs_ads.product_lifecycle_pid_label;"
    client.execute(query)
    print('Truncate Table OK', query)

    df_itemid_label_rule_human_v2 = data
    print('Columns: ', df_itemid_label_rule_human_v2.columns)
    query = 'INSERT INTO rs_ads.product_lifecycle_pid_label VALUES'
    client.execute(query, df_itemid_label_rule_human_v2.values.tolist())
    print('Write Table OK: ', query)

    # interface table
    query = """
        CREATE TABLE IF NOT EXISTS rs_ads.product_lifecycle_pid_label_all
        (
        `platform`      String,
        `SPU`                    String,
        `PID`           String,
        `pid_name`                   Nullable(String),
        `lifecycle_type`        Nullable(String),
        `add_date_goods`       Nullable(String),
        `diff_weeks_goods`        Int64,
        `start_date`           Nullable(String),
        `end_date`            Nullable(String),
        `quantity`            Nullable(Float64),
        `item_price`          Nullable(Float64),
        `sessions`            Nullable(Float64),
        `inventory_quantity_oversea_platform`  Nullable(Float64),
        `average_star`        Nullable(Float64),
        `aCoAS`                 Nullable(Float64),
        `ROAS`                  Nullable(Float64),
        `CTR`                   Nullable(Float64),
        `CPC`                   Nullable(Float64),
        `CVR`                   Nullable(Float64),
        `CPA`                   Nullable(Float64),
        `cvr_session`           Nullable(Float64),
        `len`                   Nullable(Float64),
        `label`                  Nullable(String),
        `label_y`                 Nullable(Int64),
        `smooth_quantity`    Nullable(Float64),
        `smooth_price`        Nullable(Float64),
        `promotion_flag`      Nullable(Float64),
        `current_stage`       Nullable(Int64),
        `current_stage_name`  Nullable(String),
        `products_marketing_manager` Nullable(String),
        `spu_status`          Nullable(String)
        ) ENGINE = ReplacingMergeTree()
        PRIMARY KEY (`platform`, `SPU`, `PID`,`diff_weeks_goods`)
        ORDER BY (`platform`, `SPU`,`PID`,`diff_weeks_goods`)
        SETTINGS index_granularity=8192;
    """        
    client.execute(query)
    print('Create Table OK: ', query)

    query = "TRUNCATE TABLE rs_ads.product_lifecycle_pid_label_all;"
    client.execute(query)
    print('Truncate Table OK', query)

    df_itemid_label_rule_human_v2 = data.copy()
    # 创建新列
    new_col = pd.Series(['AMAZON']*df_itemid_label_rule_human_v2.shape[0], name='platform')
    # 拼接新列和原DataFrame
    df_itemid_label_rule_human_v2 = pd.concat([new_col, df_itemid_label_rule_human_v2], axis=1)
    
    df_itemid_label_rule_human_v2_t = df_itemid_label_rule_human_v2.copy()
    df_itemid_label_rule_human_v2_t['platform'] = ['ALL'] * df_itemid_label_rule_human_v2_t.shape[0]

    df_itemid_label_rule_human_v2_t = pd.concat([df_itemid_label_rule_human_v2, df_itemid_label_rule_human_v2_t], axis=0)

    print('Columns: ', df_itemid_label_rule_human_v2_t.columns)
    query = 'INSERT INTO rs_ads.product_lifecycle_pid_label_all VALUES'
    client.execute(query, df_itemid_label_rule_human_v2_t.values.tolist())
    print('Write Table OK: ', query)
    



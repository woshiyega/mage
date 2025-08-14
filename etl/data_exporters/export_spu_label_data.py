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
    #     CREATE TABLE IF NOT EXISTS rs_ads.product_lifecycle_spu_label_detail_data
    #     (
    #     `SPU`                    String,
    #     `lifecycle_type`        Nullable(String),
    #     `add_date_spu`       Nullable(String),
    #     `diff_weeks_spu`        Int64,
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
    #     `len`                   Nullable(Float64),
    #     `label`                  Nullable(String),
    #     `label_y`                 Nullable(Int64),
    #     `smooth_quantity`        Nullable(Float64),
    #     `smooth_price`         Nullable(Float64),
    #     `promotion_flag`        Nullable(Float64),
    #     `products_marketing_manager` Nullable(String),
    #     `spu_status`          Nullable(String),
    #     `label_y_review`          Nullable(Int64),
    #     `label_y_review_flag`      Nullable(Int64),
    #     `label_review`            Nullable(String)
    #     ) ENGINE = ReplacingMergeTree()
    #     PRIMARY KEY (`SPU`,`diff_weeks_spu`)
    #     ORDER BY (`SPU`,`diff_weeks_spu`)
    #     SETTINGS index_granularity=8192;
    # """
    # client.execute(query)
    # print('Create Table OK')

    # query = "TRUNCATE TABLE rs_ads.product_lifecycle_spu_label_detail_data;"
    # client.execute(query)
    # print('Truncate Table OK')

    # df_spu_label_rule_human_v2_t = data
    # client.execute('INSERT INTO rs_ads.product_lifecycle_spu_label_detail_data VALUES', 
    #                df_spu_label_rule_human_v2_t.values.tolist())
    # print('Write Table OK')

    # query = """
    #     CREATE VIEW IF NOT EXISTS rs_ads.product_lifecycle_spu_label_t
    #     AS
    #     SELECT * FROM rs_ads.product_lifecycle_spu_label_detail_data;
    # """ 
    # client.execute(query)
    # print('Create View OK')

    query = """
        CREATE TABLE IF NOT EXISTS rs_ads.product_lifecycle_spu_label
        (
        `SPU`                    String,
        `lifecycle_type`        Nullable(String),
        `add_date_spu`       Nullable(String),
        `diff_weeks_spu`        Int64,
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
        `smooth_quantity`        Nullable(Float64),
        `smooth_price`         Nullable(Float64),
        `promotion_flag`        Nullable(Float64),
        `current_stage`       Nullable(Int64),
        `current_stage_name`  Nullable(String),
        `products_marketing_manager` Nullable(String),
        `spu_status`          Nullable(String),
        `label_y_review`          Nullable(Int64),
        `label_y_review_flag`      Nullable(Int64),
        `label_review`            Nullable(String),
        `current_stage_label_y_review`          Nullable(Int64),
        `current_stage_label_review` Nullable(String)
        ) ENGINE = ReplacingMergeTree() 
        PRIMARY KEY (`SPU`,`diff_weeks_spu`)
        ORDER BY (`SPU`,`diff_weeks_spu`)
        SETTINGS index_granularity=8192;
    """ 
    client.execute(query)
    print('Create Table OK', query)

    query = "TRUNCATE TABLE rs_ads.product_lifecycle_spu_label;"
    client.execute(query)
    print('Truncate Table OK', query)

    df_spu_label_rule_human_v2_t = data[0]
    print('Columns: ', df_spu_label_rule_human_v2_t.columns)
    query = 'INSERT INTO rs_ads.product_lifecycle_spu_label VALUES'
    client.execute(query, df_spu_label_rule_human_v2_t.values.tolist())
    print('Write Table OK', query)

    # new interface table
    query = """
        CREATE TABLE IF NOT EXISTS rs_ads.product_lifecycle_spu_label_all
        (
        `platform`               String, 
        `SPU`                    String,
        `lifecycle_type`        Nullable(String),
        `add_date_spu`       Nullable(String),
        `diff_weeks_spu`        Int64,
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
        `smooth_quantity`        Nullable(Float64),
        `smooth_price`         Nullable(Float64),
        `promotion_flag`        Nullable(Float64),
        `current_stage`       Nullable(Int64),
        `current_stage_name`  Nullable(String),
        `products_marketing_manager` Nullable(String),
        `spu_status`          Nullable(String),
        `label_y_review`          Nullable(Int64),
        `label_y_review_flag`      Nullable(Int64),
        `label_review`            Nullable(String),
        `current_stage_label_y_review`          Nullable(Int64),
        `current_stage_label_review` Nullable(String)
        ) ENGINE = ReplacingMergeTree()
        PRIMARY KEY (`platform`, `SPU`,`diff_weeks_spu`)
        ORDER BY (`platform`, `SPU`,`diff_weeks_spu`)
        SETTINGS index_granularity=8192;
    """ 
    client.execute(query)
    print('Create Table OK', query)

    query = "TRUNCATE TABLE rs_ads.product_lifecycle_spu_label_all;"
    client.execute(query)
    print('Truncate Table OK', query)

    df_spu_label_rule_human_v2_t = data[0].copy()
    # 创建新列
    new_col = pd.Series(['AMAZON']*df_spu_label_rule_human_v2_t.shape[0], name='platform')
    # 拼接新列和原DataFrame
    df_spu_label_rule_human_v2_t = pd.concat([new_col, df_spu_label_rule_human_v2_t], axis=1)
    
    df_spu_label_rule_human_v2_tt = df_spu_label_rule_human_v2_t.copy()
    df_spu_label_rule_human_v2_tt['platform'] = ['ALL'] * df_spu_label_rule_human_v2_tt.shape[0]

    df_spu_label_rule_human_v2_tt = pd.concat([df_spu_label_rule_human_v2_t, df_spu_label_rule_human_v2_tt], axis=0)

    print('Columns: ', df_spu_label_rule_human_v2_tt.columns)
    query = 'INSERT INTO rs_ads.product_lifecycle_spu_label_all VALUES'
    client.execute(query, df_spu_label_rule_human_v2_tt.values.tolist())
    print('Write Table OK', query)






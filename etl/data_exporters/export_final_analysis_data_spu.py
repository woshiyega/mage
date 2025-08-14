if 'data_exporter' not in globals():
    from mage_ai.data_preparation.decorators import data_exporter

from clickhouse_driver import Client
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
    df_spu_index_check = data[0]
    df_amazon_final_filter_analysis_spu = data[1]

    print('Table schema: df_spu_index_check \n')
    print(df_spu_index_check.dtypes)
    print('Table schema: df_amazon_final_filter_analysis_spu \n')
    print(df_amazon_final_filter_analysis_spu.dtypes)   

    query = """
        CREATE TABLE IF NOT EXISTS rs_ads.product_lifecycle_spu_index_check_data
        (
        `SPU` String,
        `lifecycle_type` Nullable(String),
        `add_date_spu` Nullable(String),
        `diff_weeks_spu` Int64,
        `start_date` Nullable(String),
        `end_date` Nullable(String),
        `quantity` Nullable(Float64),
        `item_price` Nullable(Float64),
        `sessions` Nullable(Float64),
        `inventory_quantity_oversea_platform` Nullable(Float64),
        `average_star` Nullable(Float64),
        `aCoAS` Nullable(Float64),
        `ROAS` Nullable(Float64),
        `CTR` Nullable(Float64),
        `CPC` Nullable(Float64),
        `CVR` Nullable(Float64),
        `CPA` Nullable(Float64),
        `cvr_session` Nullable(Float64),
        `len` Nullable(Float64),
        ) ENGINE = ReplacingMergeTree()
        PRIMARY KEY (`SPU`,`diff_weeks_spu`)
        ORDER BY (`SPU`,`diff_weeks_spu`)
        SETTINGS index_granularity=8192;
    """
    client.execute(query)
    print('Create Table OK: ', query)

    query = "TRUNCATE TABLE rs_ads.product_lifecycle_spu_index_check_data;"
    client.execute(query)
    print('Truncate Table OK: ', query)

    query = "INSERT INTO rs_ads.product_lifecycle_spu_index_check_data VALUES"
    client.execute(query, df_spu_index_check.values.tolist())
    print('Write Table OK:', query)

    query = """
        CREATE TABLE IF NOT EXISTS rs_ads.product_lifecycle_analysis_detail_data_spu
        (
        `SPU` String,
        `lifecycle_type` Nullable(String),
        `add_date_spu` Nullable(String),
        `diff_weeks_spu` Int64,
        `start_date` Nullable(String),
        `end_date` Nullable(String),
        `quantity` Nullable(Int64),
        `item_price` Nullable(Float64),
        `sessions` Nullable(Float64),
        `inventory_quantity_oversea_platform` Nullable(Float64),
        `average_star` Nullable(Float64),
        `aCoAS` Nullable(Float64),
        `cost` Nullable(Float64),
        `clicks` Nullable(Float64),
        `impressions` Nullable(Float64),
        `sales` Nullable(Float64),
        `conversions` Nullable(Float64),
        `item_sales` Nullable(Float64),
        `total_sales` Nullable(Float64),
        `aCoS` Nullable(Float64),
        `aSoAS` Nullable(Float64),
        `ROAS` Nullable(Float64),
        `len` Nullable(Int64),
        `cvr_session` Nullable(Float64),
        `CTR` Nullable(Float64),
        `CPC` Nullable(Float64),
        `CVR` Nullable(Float64),
        `CPA` Nullable(Float64),
        ) ENGINE = ReplacingMergeTree()
        PRIMARY KEY (`SPU`,`diff_weeks_spu`)
        ORDER BY (`SPU`,`diff_weeks_spu`)
        SETTINGS index_granularity=8192;
    """
    client.execute(query)
    print('Create Table OK: ', query)

    query = "TRUNCATE TABLE rs_ads.product_lifecycle_analysis_detail_data_spu;"
    client.execute(query)
    print('Truncate Table OK: ', query)

    query = "INSERT INTO rs_ads.product_lifecycle_analysis_detail_data_spu VALUES"
    client.execute(query, df_amazon_final_filter_analysis_spu.values.tolist())
    print('Write Table OK:', query)



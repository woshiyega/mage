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
    df_valid_series_sample = data[0]

    query = """
        CREATE TABLE IF NOT EXISTS rs_ads.quantity_prediction_pid_sample
        (
            `sale_platform` String,
            `products_id` String,
            `purchase_date_pst` String,
            `first_level_category_name` Nullable(String),
            `secondary_category_name` Nullable(String),
            `seasonal` Nullable(String),
            `quantity_ordered` Nullable(Int64),
            `item_price` Nullable(Float64),
            `net_sale` Nullable(Float64),
            `promotion_discount` Nullable(Float64),
            `refund` Nullable(Decimal(38, 8)),
            `shipping_price_discount` Nullable(Float64),
            `item_price_unit` Nullable(Float64),
            `net_sale_price_unit` Nullable(Float64),
            `sessions` Nullable(Float64),
            `page_views` Nullable(Float64),
            `seq_len` Nullable(Float64),
            `days_len` Nullable(Float64),
            `flag_promotion_day` Nullable(UInt8)
        ) ENGINE = ReplacingMergeTree()
        PRIMARY KEY (`sale_platform`,`products_id`, `purchase_date_pst`)
        ORDER BY (`sale_platform`,`products_id`, `purchase_date_pst`)
        SETTINGS index_granularity=8192;
    """
    client.execute(query)
    print('Create Table OK: ', query)

    query = "TRUNCATE TABLE rs_ads.quantity_prediction_pid_sample;"
    client.execute(query)
    print('Truncate Table OK: ', query)

    query = "INSERT INTO rs_ads.quantity_prediction_pid_sample VALUES"
    client.execute(query, df_valid_series_sample.values.tolist())
    print('Write Table OK:', query)



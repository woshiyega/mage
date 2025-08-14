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

    query = """
        CREATE TABLE IF NOT EXISTS rs_ads.product_lifecycle_analysis_detail_data
        (
            `sales_channel` String,
            `sale_platform` String,
            `shop_name` String,
            `purchase_date_pst` String,
            `order_id` String,
            `platform_status` Nullable(String),
            `msku` String,
            `quantity_ordered` Nullable(Int64),
            `currency_code` Nullable(String),
            `item_price` Nullable(Float64),
            `net_sale` Nullable(Float64),
            `MSKU` Nullable(String),
            `SPU` Nullable(String),
            `PID` Nullable(String),
            `pid_name` Nullable(String),
            `seller_sku` Nullable(String),
            `add_date` Nullable(String),
            `diff_days` Nullable(Int64),
            `diff_weeks` Nullable(Int64),
            `add_date_spu` Nullable(String),
            `add_date_spu_purchase` Nullable(String),
            `add_date_goods` Nullable(String),
            `diff_days_spu` Nullable(Int64),
            `diff_weeks_spu` Nullable(Int64),
            `diff_month_spu` Nullable(Int64),
            `diff_days_spu_purchase` Nullable(Int64),
            `diff_weeks_spu_purchase` Nullable(Int64),
            `diff_month_spu_purchase` Nullable(Int64),
            `diff_days_goods` Nullable(Int64),
            `diff_weeks_goods` Nullable(Int64),
            `diff_month_goods` Nullable(Int64),
            `lifecycle_type` Nullable(String),
            `dt_label` Nullable(String),
            `record_date` Nullable(String),
            `shop_id` Nullable(Float64),
            `sessions` Nullable(Float64),
            `record_date_review` Nullable(String),
            `MSKU_review` Nullable(String),
            `average_star` Nullable(Float64),
            `create_date` Nullable(String),
            `MSKU_ad` Nullable(String),
            `cost` Nullable(Float64),
            `clicks` Nullable(Float64),
            `impressions` Nullable(Float64),
            `sales` Nullable(Float64),
            `conversions` Nullable(Float64),
            `item_sales` Nullable(Float64),
            `total_sales` Nullable(Float64),
            `aCoAS` Nullable(Float64),
            `aCoS` Nullable(Float64),
            `aSoAS` Nullable(Float64),
            `ROAS` Nullable(Float64),
            `snapshot_dt` Nullable(String),
            `item_id` Nullable(String),
            `inventory_quantity_oversea_platform` Nullable(Float64)
        ) ENGINE = ReplacingMergeTree()
        PRIMARY KEY (`sales_channel`,`sale_platform`,`shop_name`,`purchase_date_pst`,`order_id`,`msku`)
        ORDER BY (`sales_channel`,`sale_platform`,`shop_name`,`purchase_date_pst`,`order_id`,`msku`)
        SETTINGS index_granularity=8192;
    """
    client.execute(query)
    print('Create Table OK')

    query = "TRUNCATE TABLE rs_ads.product_lifecycle_analysis_detail_data;"
    client.execute(query)
    print('Truncate Table OK')

    df_amazon_final_filter_t = data[1]
    print('Table schema: \n')
    print(df_amazon_final_filter_t.dtypes)

    client.execute('INSERT INTO rs_ads.product_lifecycle_analysis_detail_data VALUES', 
                  df_amazon_final_filter_t.values.tolist())

    print('Write Table OK')




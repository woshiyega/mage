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
    df_valid_series_feature = data[0]

    query = """
        CREATE TABLE IF NOT EXISTS rs_ads.quantity_prediction_pid_feature
        (
            products_id                          String,
            purchase_date_pst                    String,
            sale_platform                        String,
            first_level_category_name            Nullable(String),
            secondary_category_name              Nullable(String),
            seasonal                             Nullable(String),
            quantity_ordered                     Nullable(float64),
            item_price                           Nullable(float64),
            net_sale                             Nullable(float64),
            promotion_discount                   Nullable(float64),
            refund                               Nullable(float64),
            shipping_price_discount              Nullable(float64),
            item_price_unit                     Nullable(float64),
            net_sale_price_unit                 Nullable(float64),
            sessions                            Nullable(float64),
            page_views                          Nullable(float64),
            seq_len                             Nullable(float64),
            days_len                            Nullable(float64),
            flag_promotion_day                     Nullable(bool),
            date                         Nullable(datetime64[ns]),
            day_of_week                         Nullable(float64),
            month                               Nullable(float64),
            is_weekend                          Nullable(float64),
            day_of_week_sin                     Nullable(float64),
            day_of_week_cos                     Nullable(float64),
            rolling_3d_mean                     Nullable(float64),
            rolling_3d_std                      Nullable(float64),
            rolling_7d_mean                     Nullable(float64),
            rolling_7d_std                      Nullable(float64),
            rolling_14d_mean                    Nullable(float64),
            rolling_14d_std                     Nullable(float64),
            rolling_21d_mean                    Nullable(float64),
            rolling_21d_std                     Nullable(float64),
            rolling_30d_mean                    Nullable(float64),
            rolling_30d_std                     Nullable(float64),
            trend_7d_slope                      Nullable(float64),
            target                              Nullable(float64)
        ) ENGINE = ReplacingMergeTree()
        PRIMARY KEY (`sale_platform`,`products_id`, `purchase_date_pst`)
        ORDER BY (`sale_platform`,`products_id`, `purchase_date_pst`)
        SETTINGS index_granularity=8192;
    """
    client.execute(query)
    print('Create Table OK: ', query)

    query = "TRUNCATE TABLE rs_ads.quantity_prediction_pid_feature;"
    client.execute(query)
    print('Truncate Table OK: ', query)

    query = "INSERT INTO rs_ads.quantity_prediction_pid_feature VALUES"
    client.execute(query, df_valid_series_feature.values.tolist())
    print('Write Table OK:', query)



if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

from clickhouse_driver import Client
import pandas as pd

def my_getdata_clickhouse(query):
    client = Client(
    host='192.168.31.61',
    port=19000,
    user='ads',
    password='ads@rsjc1234',
    #database='rs_dw'
    )
        
    data = client.execute(query)
    
    # Convert to pandas DataFrame
    df = pd.DataFrame(data)
    
    # Close connection
    client.disconnect()
    
    return df

@data_loader
def load_data(*args, **kwargs):
    """
    Template code for loading data from any source.

    Returns:
        Anything (e.g. data frame, dictionary, array, int, str, etc.)
    """
    # Specify your data loading logic here
    query = """
        CREATE VIEW IF NOT EXISTS rs_ads.stats_traffic_sales_msku_platform_all
        AS
        SELECT
            a.sales_channel AS sales_channel,
            record_date,
            shop_id,
            shop_name,
            asin,
            MSKU,
            state,
            sessions,
            page_views,
            quantity_ordered,
            product_sales,
            spu,
            products_id,
            products_name,
            seller_sku,
            add_date
        FROM
        (
            SELECT
                sales_channel,
                record_date,
                shop_id,
                shop_name,
                asin,
                MSKU,
                state,
                sessions,
                page_views,
                total_order_items + total_order_items_b2b AS quantity_ordered,
                ordered_product_sales + ordered_product_sales_b2b AS product_sales
            FROM rs_dw.stats_traffic_sale_msku_daily stsmd
            LEFT JOIN (SELECT DISTINCT shop_id, sales_channel FROM rs_dw.erp_shop_info ) AS esi
            ON stsmd.shop_id == esi.shop_id
        ) AS a
        LEFT JOIN
        (
            SELECT DISTINCT
                msku,
                spu,
                products_id,
                products_name
            FROM
            (
                SELECT
                    *,
                    row_number() OVER (PARTITION BY msku ORDER BY products_id DESC) AS rno
                FROM rs_dw.e_products_mapping
            ) AS tmp
            WHERE rno = 1
        ) AS b ON a.MSKU = b.msku
        LEFT JOIN
        (
            SELECT DISTINCT
                sales_channel,
                seller_sku,
                toDate(add_date) AS add_date
            FROM
            (
                SELECT
                    ess.*,
                    row_number() OVER (PARTITION BY seller_sku ORDER BY add_date ASC) AS rno,
                    sales_channel
                FROM e_rsjc.e_sale_selling AS ess
                LEFT JOIN (SELECT DISTINCT shop_id, sales_channel FROM rs_dw.erp_shop_info) AS esi
                ON ess.market_id == esi.shop_id
            ) AS tmp
            WHERE rno = 1
        ) AS c ON (a.MSKU = c.seller_sku) AND (a.sales_channel = c.sales_channel);
    """

    df = my_getdata_clickhouse(query)
    print('CREATE VIEW: ', query)

    query = """
        SELECT * FROM rs_ads.stats_traffic_sales_msku_platform_all;
    """
    df_sessions_data = my_getdata_clickhouse(query)
    print('SELECT: ', query)
    df_sessions_data.columns = [
        'sales_channel'
        ,'record_date'
        ,'shop_id'
        ,'shop_name'
        ,'asin'
        ,'MSKU'
        ,'state'
        ,'sessions'
        ,'page_views'
        ,'quantity_ordered'
        ,'product_sales'
        ,'spu'
        ,'products_id'
        ,'products_name'
        ,'seller_sku'
        ,'add_date'
        ]
    print('df_sessions_data: ', df_sessions_data.shape)
    print('df_sessions_data: ', df_sessions_data.head())
    

    return df_sessions_data


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

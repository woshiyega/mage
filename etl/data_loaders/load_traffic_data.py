import io
import pandas as pd
import requests
from clickhouse_driver import Client

if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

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
def load_data_from_api(*args, **kwargs):
    """
    Template for loading data from API
    """
    # url = ''
    # response = requests.get(url)
    # return pd.read_csv(io.StringIO(response.text), sep=',')

    query = """
        SELECT 
            `a.record_date` AS record_date, 
            `a.shop_id` AS shop_id, 
            `a.shop_name` AS shop_name, 
            `a.asin` AS asin, 
            `a.MSKU` AS msku, 
            `a.state` AS state, 
            `a.sessions` AS sessions, 
            `a.page_views` AS page_views, 
            `a.quantity_ordered` AS quantity_ordered, 
            `a.product_sales` AS product_sales, 
            `b.MSKU` AS MSKU, 
            `b.SPU` AS SPU, 
            `b.商品ID/组合ID` AS PID, 
            `b.名称` AS pid_name, 
            `c.seller_sku` AS seller_sku, 
            `c.add_date` AS add_date
        FROM rs_ads.stats_traffic_sales_msku_spu_lifecycle_amazon_plus;
    """

    df_stats_traffic_sales_msku_spu_lifecycle_amazon_plus = my_getdata_clickhouse(query)
    df_stats_traffic_sales_msku_spu_lifecycle_amazon_plus.columns = [
        'record_date', 'shop_id', 'shop_name', 'asin', 'msku', 'state', 'sessions',
        'page_views', 'quantity_ordered', 'product_sales', 'MSKU', 'SPU', 'PID', 'pid_name',
        'seller_sku', 'add_date'
    ]
    df_stats_traffic_sales_msku_spu_lifecycle_amazon_plus['record_date'] = df_stats_traffic_sales_msku_spu_lifecycle_amazon_plus['record_date'].astype(str)
    df_stats_traffic_sales_msku_spu_lifecycle_amazon_plus['add_date'] = df_stats_traffic_sales_msku_spu_lifecycle_amazon_plus['add_date'].astype(str)

    print('df_stats_traffic_sales_msku_spu_lifecycle_amazon_plus: ', df_stats_traffic_sales_msku_spu_lifecycle_amazon_plus.shape)
    print('df_stats_traffic_sales_msku_spu_lifecycle_amazon_plus:\n ', df_stats_traffic_sales_msku_spu_lifecycle_amazon_plus.head())

    return df_stats_traffic_sales_msku_spu_lifecycle_amazon_plus


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

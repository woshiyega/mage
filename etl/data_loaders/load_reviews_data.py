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
            record_date, 
            ts, 
            MSKU, 
            market_id, 
            shop_name, 
            average_star, 
            review_quantity, 
            rating_quantity, 
            asin, 
            variation_asin, 
            title, 
            brand_name, 
            state, 
            add_date
        FROM rs_ads.lifecycle_customer_review_msku_daily_amazon;
    """
    df_reviews_amazon = my_getdata_clickhouse(query)
    df_reviews_amazon.columns = [
        'record_date', 'ts', 'MSKU', 'market_id', 'shop_name', 'average_star', 'review_quantity', 
        'rating_quantity', 'asin', 'variation_asin', 'title', 'brand_name', 'state', 'add_date'
    ]
    df_reviews_amazon['record_date'] = df_reviews_amazon['record_date'].astype(str)
    df_reviews_amazon['ts'] = df_reviews_amazon['ts'].astype(str)
    print('df_reviews_amazon: ', df_reviews_amazon.shape)
    print('df_reviews_amazon:\n ', df_reviews_amazon.head())

    return df_reviews_amazon


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

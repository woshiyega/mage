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
            create_date, 
            MSKU, 
            shop_name, 
            asin, 
            brand_name, 
            currency, 
            cost, 
            clicks, 
            impressions, 
            sales, 
            conversions, 
            item_sales, 
            total_sales, 
            CTR, 
            CPC, 
            CVR, 
            aCoS, 
            aCoAS, 
            aSoAS, 
            ROAS,
            rno
        FROM 
        (
            SELECT *, ROW_NUMBER() OVER(PARTITION BY create_date,MSKU,shop_name ORDER BY asin DESC) rno FROM rs_dw.ads_product_summary_report
        ) tmp 
        WHERE rno=1;
    """
    df_ads_product = my_getdata_clickhouse(query)
    df_ads_product.columns = ['create_date', 'MSKU', 'shop_name', 'asin', 'brand_name', 'currency', 'cost', 'clicks', 'impressions', 'sales', 'conversions', 'item_sales', 'total_sales', 'CTR', 'CPC', 'CVR', 'aCoS', 'aCoAS', 'aSoAS', 'ROAS', 'rno']
    df_ads_product['create_date'] = df_ads_product.apply(lambda r: str(r['create_date'])[:10], axis=1)
    df_ads_product = df_ads_product.rename(columns={'MSKU':'MSKU_ad'})
    print('df_ads_product: ', df_ads_product.shape)
    print('df_ads_product:\n ', df_ads_product.head())

    return df_ads_product


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

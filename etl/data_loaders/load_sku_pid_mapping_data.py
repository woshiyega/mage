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
    # sku关联出商品id: 读入映射表
    query = """
        SELECT 
            sku, 
            SPU, 
            `商品ID/组合ID` AS PID,
            rno
        FROM
        (
            SELECT *, ROW_NUMBER() OVER(PARTITION BY sku ORDER BY `商品ID/组合ID` DESC) rno 
            FROM rs_ads.product_lifecycle_sku_to_productid_tmp
        ) tmp
        WHERE rno = 1;
    """
    df_sku2productid = my_getdata_clickhouse(query)
    df_sku2productid.columns = ['sku', 'SPU', 'PID', 'rno']
    df_sku2productid = df_sku2productid.rename(columns={'SPU':'SPU_m', 'PID':'item_id'})
    print('df_sku2productid: ', df_sku2productid.shape)
    print('df_sku2productid:\n ', df_sku2productid.head())

    return df_sku2productid



@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

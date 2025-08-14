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
        SELECT DISTINCT 
            `系统款型` AS SPU,
            `款型等级` AS spu_status
        FROM rs_ads.product_lifecycle_spu_label_taotai
    """

    df_lifecycle_spu_label_taotai = my_getdata_clickhouse(query)
    df_lifecycle_spu_label_taotai.columns = ['SPU', 'spu_status']
    print('df_lifecycle_spu_label_taotai: ', df_lifecycle_spu_label_taotai.shape)
    print('df_lifecycle_spu_label_taotai:\n', df_lifecycle_spu_label_taotai.head())

    return df_lifecycle_spu_label_taotai



@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

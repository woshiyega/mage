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
            spu, 
            project_leader as products_marketing_manager, 
            count(DISTINCT spu) cnt 
        FROM rs_dw.e_products_mapping epm 
        WHERE spu != '-' AND spu != ''
        GROUP BY spu, project_leader
        ORDER BY project_leader, spu
        ;
    """
    df_spu_manager = my_getdata_clickhouse(query);
    df_spu_manager.columns = ['spu', 'products_marketing_manager', 'cnt']
    print('df_spu_manager: ', df_spu_manager.shape)
    print('df_spu_manager:\n ', df_spu_manager.head())
    
    return df_spu_manager



@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

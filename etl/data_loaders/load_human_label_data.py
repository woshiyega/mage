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
            lifecycle_type, 
            SPU, 
            dt_label, 
            sales_W39, 
            sales_W40, 
            sales_W42, 
            sales_W43, 
            sales_W44, 
            sales_W45, 
            sales_W46, 
            sales_W47, 
            quantity_W39, 
            quantity_W40, 
            quantity_W42, 
            quantity_W43, 
            quantity_W44, 
            quantity_W45, 
            quantity_W46, 
            quantity_W47, 
            profit_W39, 
            profit_W40, 
            profit_W42, 
            profit_W43, 
            profit_W44, 
            profit_W45, 
            profit_W46, 
            profit_W47
        FROM rs_ads.product_lifecycle_label_human_his;
    """

    df_lc_spu_label = my_getdata_clickhouse(query)
    df_lc_spu_label.columns = ['lifecycle_type', 'SPU', 'dt_label', 'sales_W39', 'sales_W40', 'sales_W42', 'sales_W43', 'sales_W44', 'sales_W45', 'sales_W46', 'sales_W47', 'quantity_W39', 'quantity_W40', 'quantity_W42', 'quantity_W43', 'quantity_W44', 'quantity_W45', 'quantity_W46', 'quantity_W47', 'profit_W39', 'profit_W40', 'profit_W42', 'profit_W43', 'profit_W44', 'profit_W45', 'profit_W46', 'profit_W47']
    print('df_lc_spu_label: ', df_lc_spu_label.shape)
    print('df_lc_spu_label:\n ', df_lc_spu_label.head())

    return df_lc_spu_label

@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

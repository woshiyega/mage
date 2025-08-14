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
            platform,
            SPU,
            yyyy,
            period_week,
            week,
            start_date,
            end_date,
            daily_quantity,
            daily_sales,
            daily_refund,
            daily_gross_profit,
            daily_cost,
            price,
            w_start_date,
            w_end_date
        FROM rs_ads.product_lifecycle_gross_profit_spu_amazon
    """
    df_gross_profit_spu = my_getdata_clickhouse(query)
    df_gross_profit_spu.columns = ['platform', 'SPU', 'yyyy', 'period_week', 'week', 'start_date_dt', 'end_date_dt',
    'daily_quantity', 'daily_sales', 'daily_refund', 'daily_gross_profit', 'daily_cost', 'daily_price',
    'w_start_date', 'w_end_date'
    ]
    df_gross_profit_spu['start_date_dt'] = df_gross_profit_spu['start_date_dt'].astype(str)
    df_gross_profit_spu['end_date_dt'] = df_gross_profit_spu['end_date_dt'].astype(str)

    print('df_gross_profit_spu: ', df_gross_profit_spu.shape)

    return df_gross_profit_spu


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

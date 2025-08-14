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
            SKU, 
            snapshot_dt, 
            SPU, 
            `海外仓及平台仓在仓数量_sum`, 
            `海外仓在仓数量_sum`, 
            `平台仓在仓数量_sum`, 
            `FBA仓在仓数量_sum`, 
            `CG仓在仓数量_sum`, 
            `在仓+在途+在采_数量_sum`, 
            `海外仓及平台仓在仓+二程调拨数量_sum`
        FROM rs_ads.vw_storage_report_sku_spu_plus;
    """
    df_vw_storage_report_sku_spu = my_getdata_clickhouse(query)
    df_vw_storage_report_sku_spu.columns = [
        'SKU', 'snapshot_dt', 'SPU', '海外仓及平台仓在仓数量_sum',
        '海外仓在仓数量_sum', '平台仓在仓数量_sum', 'FBA仓在仓数量_sum',
        'CG仓在仓数量_sum', '在仓+在途+在采_数量_sum', '海外仓及平台仓在仓+二程调拨数量_sum'
    ]
    df_vw_storage_report_sku_spu['snapshot_dt'] = df_vw_storage_report_sku_spu['snapshot_dt'].astype(str)
    print('df_vw_storage_report_sku_spu: ', df_vw_storage_report_sku_spu.shape)
    print('df_vw_storage_report_sku_spu:\n ', df_vw_storage_report_sku_spu.head())

    return df_vw_storage_report_sku_spu


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

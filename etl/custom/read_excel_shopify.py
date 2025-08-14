from mage_ai.settings.repo import get_repo_path
from mage_ai.io.config import ConfigFileLoader
from mage_ai.io.s3 import S3
from os import path

if 'custom' not in globals():
    from mage_ai.data_preparation.decorators import custom
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from minio import Minio
import io
import os
import pandas as pd

@custom
def transform_custom(data, *args, **kwargs):
    client = Minio(
      '192.168.31.55:60005',
      secure=False,
      access_key= '8hKoHFJY1yASAd62a4r2', #  
      secret_key= 'J0K3XXTDThHgFuC0nId7YpCKY809CqMPct0BeVnd', # 
      )
    #bigdata/refund/Wayfair
    objects = client.list_objects('bigdata','refund','Wayfair')

    # print(data)
    results = []
    if len(data) == 0:
        return None
    col=data.iloc[:,0]
    list_file_name = col.values
    if len(list_file_name) == 0:
        return None
    for obj in objects:
        if ('xlsx' in obj.object_name) and (obj.object_name in list_file_name):
            try:
                d = client.get_object('bigdata', obj.object_name)
                data_io = io.BytesIO()
                data_io.write(d.read())
                data_io.seek(0)
                df = pd.read_excel(data_io,header = 0,names=['transaction_date','type','order','card_brand','card_source'
                ,'payout_status','payout_date','available_on','amount','fee','net','checkout','payment_method_name'
                ,'presentment_amount','presentment_currency','currency'])
                f_df = df[df['type'].isin(['chargeback','refund'])]
                results.append(f_df)
                '''
                parquet_file = 's3://dw-input/' + obj.object_name
                print(parquet_file)
                storage_conf = {'endpoint_url':'http://192.168.31.55:60005',"key":"iPTfuDH0zfWR3PDJNVc2","secret":"YQBN0wvTswFBprvEboxTzYRcA5QEUpBK6svbNK5c"}
                result = pd.read_parquet(parquet_file, engine='pyarrow',storage_options=storage_conf)
                print(result.head())
                # client.fget_object('dw-input', obj.object_name, obj.object_name)
                '''
            except Exception as e:
                pass  
    
    if len(results) > 0:
    
        result_data = pd.concat(results)

        return result_data

    else:
        return None


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

from mage_ai.settings.repo import get_repo_path
from mage_ai.io.config import ConfigFileLoader
from mage_ai.io.s3 import S3
from os import path
# import xlrd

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
    objects = client.list_objects('bigdata','物流费用上传','/')

    # print(data)
    results = []
    if len(data) == 0:
        return None
    col=data.iloc[:,0]
    list_file_name = col.values
    if len(list_file_name) == 0:
        return None

    for obj in objects:
        if ('xlsx' in obj.object_name) and ('转CG仓二程' in obj.object_name) and (obj.object_name in list_file_name):
            try:
                d = client.get_object('bigdata', obj.object_name)

                # print(obj.object_name)

                data_io = io.BytesIO()
                data_io.write(d.read())
                data_io.seek(0)
                # df_date = pd.read_excel(data_io,usecols="A:C",names=['A','B','C'])
                # # print(df)
                # df_date = df.loc[0,'C']
                df = pd.read_excel(data_io, header = 0)

                df = df.loc[:,['Consolidated Order (ACN)','Charge Amount','Charge Date','Event Date']]

                df.rename(columns={'Consolidated Order (ACN)':'acn','Charge Amount':'charge_amount'
                ,'Charge Date':'charge_date','Event Date':'event_date'}, inplace=True)

                df['month_key'] = (obj.object_name[-13:-9]) + '-' + (obj.object_name[-8:-6])

                results.append(df)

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
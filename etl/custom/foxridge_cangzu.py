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
        if ('xlsx' in obj.object_name) and ('foxridge' in obj.object_name.lower()) and (obj.object_name in list_file_name):
            try:
                d = client.get_object('bigdata', obj.object_name)
                data_io = io.BytesIO()
                data_io.write(d.read())
                data_io.seek(0)
                # df = pd.read_excel(data_io,header = 0,usecols="A:K",sheet_name=["仓租SAV","仓租ALNJ","仓租ALLA","仓租MEM"])
                df = pd.read_excel(data_io,header = 0,usecols="A:K",sheet_name="仓租SAV")
                df.dropna(subset=['费用时间'], inplace = True)
                df = df[df['费用'] > 0]
                df.rename(columns={'仓库编号': 'store_id', 'SKU':'sku'
                ,'费用':'fee','费用时间':'fee_time'}, inplace=True)
                df=df.loc[:,['store_id','sku','fee','fee_time']]
                results.append(df)

                df = pd.read_excel(data_io,header = 0,usecols="A:K",sheet_name="仓租ALNJ")
                df.dropna(subset=['费用时间'], inplace = True)
                df = df[df['费用'] > 0]
                df.rename(columns={'仓库编号': 'store_id', 'SKU':'sku'
                ,'费用':'fee','费用时间':'fee_time'}, inplace=True)
                df=df.loc[:,['store_id','sku','fee','fee_time']]
                results.append(df)

                df = pd.read_excel(data_io,header = 0,usecols="A:K",sheet_name="仓租ALLA")
                df.dropna(subset=['费用时间'], inplace = True)
                df = df[df['费用'] > 0]
                df.rename(columns={'仓库编号': 'store_id', 'SKU':'sku'
                ,'费用':'fee','费用时间':'fee_time'}, inplace=True)
                df=df.loc[:,['store_id','sku','fee','fee_time']]
                results.append(df)

                df = pd.read_excel(data_io,header = 0,usecols="A:K",sheet_name="仓租Mem")
                df.dropna(subset=['费用时间'], inplace = True)
                df = df[df['费用'] > 0]
                df.rename(columns={'仓库编号': 'store_id', 'SKU':'sku'
                ,'费用':'fee','费用时间':'fee_time'}, inplace=True)
                df=df.loc[:,['store_id','sku','fee','fee_time']]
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

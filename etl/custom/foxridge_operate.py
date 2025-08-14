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
                df = pd.read_excel(data_io,header = 0,usecols="A:P",sheet_name="MEM")
                df.dropna(subset=['Order Number'], inplace = True)
                df=df.loc[:,['Date','Order Number','Tracking Number','Out Amount','Fee Type','SKU'
                ,'Weight(LB)','store']]
                df.rename(columns={'Date': 'date_key', 'Out Amount':'out_amount'
                ,'Fee Type':'fee_type','SKU':'sku','Order Number':'order_no','Tracking Number':'tracking_no'
                ,'Weight(LB)':'weight'}, inplace=True)
                results.append(df)

                df = pd.read_excel(data_io,header = 0,usecols="A:P",sheet_name="ALNJ1")
                df.dropna(subset=['Order Number'], inplace = True)
                df=df.loc[:,['Date','Order Number','Tracking Number','Out Amount','Fee Type','SKU',
                'Weight(LB)','store']]
                df.rename(columns={'Date': 'date_key', 'Out Amount':'out_amount'
                ,'Fee Type':'fee_type','SKU':'sku','Order Number':'order_no','Tracking Number':'tracking_no'
                ,'Weight(LB)':'weight'}, inplace=True)
                results.append(df)

                df = pd.read_excel(data_io,header = 0,usecols="A:P",sheet_name="ALLA1")
                df.dropna(subset=['Order Number'], inplace = True)
                df=df.loc[:,['Date','Order Number','Tracking Number','Out Amount','Fee Type','SKU',
                'Weight(LB)','store']]
                df.rename(columns={'Date': 'date_key', 'Out Amount':'out_amount'
                ,'Fee Type':'fee_type','SKU':'sku','Order Number':'order_no','Tracking Number':'tracking_no'
                ,'Weight(LB)':'weight'}, inplace=True)
                results.append(df)

                df = pd.read_excel(data_io,header = 0,usecols="A:P",sheet_name="SAV1")
                df.dropna(subset=['Order Number'], inplace = True)
                df=df.loc[:,['Date','Order Number','Tracking Number','Out Amount','Fee Type','SKU'
                ,'Weight(LB)','store']]
                df.rename(columns={'Date': 'date_key', 'Out Amount':'out_amount'
                ,'Fee Type':'fee_type','SKU':'sku','Order Number':'order_no','Tracking Number':'tracking_no'
                ,'Weight(LB)':'weight'}, inplace=True)
                results.append(df)

                df = pd.read_excel(data_io,header = 0,usecols="A:P",sheet_name="3PL")
                df.dropna(subset=['Order Number'], inplace = True)
                df=df.loc[:,['Date','Order Number','Tracking Number','Out Amount','Fee Type','SKU'
                ,'Weight(LB)','store']]
                df.rename(columns={'Date': 'date_key', 'Out Amount':'out_amount'
                ,'Fee Type':'fee_type','SKU':'sku','Order Number':'order_no','Tracking Number':'tracking_no'
                ,'Weight(LB)':'weight'}, inplace=True)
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
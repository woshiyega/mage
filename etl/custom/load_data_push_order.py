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
    objects = client.list_objects('bigdata','物流推单','/')


    # print(data)
    results = []
    if len(data) == 0:
        return None
    col=data.iloc[:,0]
    list_file_name = col.values
    if len(list_file_name) == 0:
        return None
    # and ('3月份' in obj.object_name)
    for obj in objects:
        if ('xlsx' in obj.object_name) and ('2025' in obj.object_name) and (obj.object_name in list_file_name):
            #and ('12.31' in obj.object_name) 
            try:
                d = client.get_object('bigdata', obj.object_name)
                data_io = io.BytesIO()
                data_io.write(d.read())
                data_io.seek(0)
                df = pd.read_excel(data_io,header = 0)
                
                df.rename(columns={
                    'order-id': 'order_id', '平台单号': 'order_id', 
                    'order-item-id': 'order_item_id', 'seller sku': 'msku', 
                    'MSKU':'msku',
                    'SKU':'sku',
                    '推单日期':'date',
                    'ID':'id','类型': 'type', '配仓': 'storehouse', 
                    '追踪号': 'tracking_no', '数量': 'quantity',
                    '收件人姓名': 'recipient_name', 'recipient-name':'recipient_name','收件人电话': 'buyer_phone_number',
                    '详细地址': 'ship_address_1',
                    'ship-address-2': 'ship_address_2', 
                    '城市': 'ship_city', 'ship-city':'ship_city',
                    '省/州': 'ship_state', 
                    'ship-state':'ship_state',
                    '国家/地区编码': 'ship_country', 'ship-country':'ship_country',
                    '收件人邮编': 'ship_postal_code',
                    '重量 oz': 'weight_oz', '物流渠道': 'logistics_channel'
                }, inplace=True)

                print(df)
                df.dropna(subset=['order_id'], inplace = True)
                # df['date'] = pd.to_datetime(df['date'])
                df['date'] = df['date'].astype('str')
                # df = df.loc[:,['id','date','order_id','order_item_id','msku','sku','quantity','type','storehouse']] 
                df = df.loc[:,['id','date','order_id','msku','sku','quantity','type','storehouse','tracking_no', 'logistics_channel' ]] 

                df['quantity'].fillna(0, inplace=True)

                # print(df)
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

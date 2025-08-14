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
    # 初始化一个列表来存储所有的DataFrame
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
                # 读取Excel文件
                df = pd.read_excel(data_io, sheet_name='Wayrair-LTL', header=None,usecols='A:G')
                


                # 遍历每一行
                i = 0
                n = 0
                while i < len(df):
                    row = df.iloc[i]

                    if isinstance(row[0], str) and row[0].startswith('sku'):
                        # 找到SKU开头的行，开始提取数据
                        sku_rows = []

                        # 提取SKU下面的所有行，直到遇到空行
                        j = i + 1
                        while j < len(df) and not pd.isna(df.iloc[j][0]):
                            sku_rows.append(df.iloc[j])
                            j += 1

                        # 跳过空行后的4行，找到第5行的第4列
                        k = j + 5
                        
                        if k < len(df) and not pd.isna(df.iloc[k][3]):
                            additional_value = df.iloc[k][3]

                            # 创建DataFrame
                            sku_df = pd.DataFrame(sku_rows)
                            sku_df = sku_df.loc[:,[0,1,2]]
                            sku_df['c_id'] = n
                            sku_df['amount'] = additional_value
                            sku_df['store'] = 'wayfair'
                            sku_df['month_key'] = (obj.object_name[-13:-9]) + '-' + (obj.object_name[-8:-6])
                            sku_df.rename(columns={0: 'sku', 1:'desc', 2:'quantity'}, inplace=True)
                            # 添加到列表中
                            results.append(sku_df)
                            n = n + 1

                        # 更新索引到下一次循环的位置
                        i = k

                    else:
                        i += 1
                
                df = pd.read_excel(data_io, sheet_name='FTL加拿大', header=None,usecols='A:G')

                # 遍历每一行
                i = 0
                while i < len(df):
                    row = df.iloc[i]

                    if isinstance(row[0], str) and row[0].startswith('sku'):
                        # 找到SKU开头的行，开始提取数据
                        sku_rows = []

                        # 提取SKU下面的所有行，直到遇到空行
                        j = i + 1
                        while j < len(df) and not pd.isna(df.iloc[j][0]):
                            sku_rows.append(df.iloc[j])
                            j += 1

                        # 跳过空行后的4行，找到第5行的第4列
                        k = j + 5
                        if k < len(df) and not pd.isna(df.iloc[k][3]):
                            additional_value = df.iloc[k][3]

                            # 创建DataFrame
                            sku_df = pd.DataFrame(sku_rows)
                            sku_df = sku_df.loc[:,[0,1,2]]
                            sku_df['c_id'] = n
                            sku_df['amount'] = additional_value
                            sku_df['store'] = 'canada'
                            sku_df['month_key'] = (obj.object_name[-13:-9]) + '-' + (obj.object_name[-8:-6])
                            sku_df.rename(columns={0: 'sku', 1:'desc', 2:'quantity'}, inplace=True)
                            # 添加到列表中
                            results.append(sku_df)
                            n = n + 1

                        # 更新索引到下一次循环的位置
                        i = k

                    else:
                        i += 1


            except Exception as e:
                pass  

    if len(results) > 0:
    
        result_data = pd.concat(results, ignore_index=True)

        return result_data

    else:
        return None


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
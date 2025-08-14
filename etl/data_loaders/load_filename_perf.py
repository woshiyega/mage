from mage_ai.settings.repo import get_repo_path
from mage_ai.io.config import ConfigFileLoader
from mage_ai.io.s3 import S3
from os import path
if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from minio import Minio
import io
import os
import pandas as pd


@data_loader
def load_from_s3_bucket(*args, **kwargs):
    """
    Template for loading data from a S3 bucket.
    Specify your configuration settings in 'io_config.yaml'.

    Docs: https://docs.mage.ai/design/data-loading#s3
    """
    client = Minio(
      '192.168.31.55:60005',
      secure=False,
      access_key= '8hKoHFJY1yASAd62a4r2', #  
      secret_key= 'J0K3XXTDThHgFuC0nId7YpCKY809CqMPct0BeVnd', # 
      )
    #bigdata/refund/Wayfair
    objects = client.list_objects('bigdata','Wayfair-运营表现月度数据','Option Drill Down')
    file_atrribute = []
    #print(obj.object_name)
    for obj in objects:
    # data_collect = ''.join(obj.object_name)
    # data_collect = ''.join(str(obj.last_modified)[0:19])
      atrribute_list = []
      atrribute_list.append(obj.object_name)
      atrribute_list.append(str(obj.last_modified)[0:19])
      file_atrribute.append(atrribute_list)
  
    if len(file_atrribute) > 0:
      df = pd.DataFrame(file_atrribute, columns=['file_name','last_modified'])
      return df[df['file_name'].str.contains('')]
    else:
      return None

@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

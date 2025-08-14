from mage_ai.settings.repo import get_repo_path
from mage_ai.io.config import ConfigFileLoader
from mage_ai.io.s3 import S3
from minio import Minio
import pandas as pd
from datetime import datetime
from io import BytesIO
from os import path
if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@data_loader
def load_from_s3_bucket(*args, **kwargs):
    """
    Template for loading data from a S3 bucket.
    Specify your configuration settings in 'io_config.yaml'.

    Docs: https://docs.mage.ai/design/data-loading#s3
    """
    client = Minio(
    "192.168.31.55:60005",
    access_key="F8oNjuelR3bNTTDqanLs",
    secret_key="nHf5C1wHxC9CRitidgFnNtilC2iN3RJiskPpsEcB",
    secure=False
    )
    bucket_name = 'bigdata'
    object_name = 'advertisement/Wayfair/product/10.24 PD.xlsx'
    response = client.get_object(bucket_name, object_name)
    excel_file = BytesIO(response.read())
    df = pd.read_excel(excel_file, engine='openpyxl')
    column_mapping ={
        'click_through_rate_%':'click_through_rate'
    }
    df.rename(columns=column_mapping, inplace=True)        
    return df 


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

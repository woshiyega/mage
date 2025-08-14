import io
import pandas as pd
import requests
if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from minio import Minio
import os
from pathlib import Path
import pandas as pd
from etl.utils.pandas_bucket import PandasBucket

@data_loader
def load_data_from_api(*args, **kwargs):
    """
    Template for loading data from API
    """
    results = []
    pb = PandasBucket(name='dw-input')
    objects = pb.list_objects(prefix="辅助表定义")
    for obj in objects:
        fn = Path(obj.object_name)
        tbl_name = fn.stem 
        try:
            tmp = pb.read(obj.object_name)
            tmp['table_name'] = tbl_name
            results.append(tmp)
        except:
            print("Error load:", tbl_name)
    data = pd.concat(results)
    return data
    


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

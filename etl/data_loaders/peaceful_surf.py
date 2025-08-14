import io
import pandas as pd
import requests
if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
import pytz


@data_loader
def load_data_from_api(*args, **kwargs):
    """
    Template for loading data from API
    """
    url = 'https://api.jiandaoyun.com/api/v5/app/entry/data/list'
    response = requests.get(url)
    dt = pd.to_datetime('2024-12-21T04:20:21.000Z', utc=True)
    target_timezone = pytz.timezone('Asia/Shanghai')
    local_dt = dt.tz_convert(target_timezone)
    formatted_time = local_dt.strftime('%Y-%m-%d %H:%M:%S')
    print(formatted_time)
    return pd.read_csv(io.StringIO(response.text), sep=',')


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

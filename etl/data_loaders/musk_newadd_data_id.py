import io
import pandas as pd
import requests
import json
if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@data_loader
def load_data_from_api(*args, **kwargs):
    """
    Template for loading data from API
    """
    url = 'https://api.jiandaoyun.com/api/v5/app/entry/data/list'
    headers = {
        "Authorization": f"Bearer eCG8nm46n6ajtK7RJBf4XCkGIoKQhBIO",
        "Content-Type": "application/json"
    }
    df = args[0]
    data_id = df.iloc[0]['data_id']

    while True:
        payload = {
            "app_id": "66f7d3ce2d1da53c87425cf5",
            "entry_id": "66f93889d7f58af997fae938",
            "data_id": data_id
        }
        
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        
        if response.status_code == 200:
            response_data = response.json()
            data_list = response_data.get("data", [])
            
            if not data_list:
                if data_id:
                    return pd.DataFrame([{'data_id': data_id}])
                    print("没有更多数据")
                    break  # 跳出循环，因为没有更多数据了
            else:                
                last_entry = data_list[-1] if data_list else {}
                data_id = last_entry.get("_id")
                print(data_id)

        else:
            print(f"请求失败，状态码：{response.status_code}")
            break  # 如果请求失败，也跳出循环


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

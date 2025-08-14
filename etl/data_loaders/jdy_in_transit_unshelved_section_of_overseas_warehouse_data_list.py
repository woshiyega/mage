import io
import pandas as pd
import requests
if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from datetime import datetime, timedelta
import json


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
    data_id = None
    all_flat_records = [] 
    date_end = kwargs['execution_date'].strftime('%Y-%m-%d')
    today = datetime.now()
    limit=100
    date_seven_days_ago = today - timedelta(days=7)
    date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    while True:
        payload = {
            "app_id": "66f7d3ce2d1da53c87425cf5",
            "entry_id": "67b847dae00065a79001ed46",
            "data_id": data_id,
            "limit": limit,
            "filter": {
                "rel": "and",
                "cond": [
                    {
                        "field": "updateTime",
                        "type": "datetime",
                        "method": "range",
                        "value": [date_start, date_end]
                    }
                ]
            }
        }
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        
        if response.status_code == 200:
            response_data = response.json()
            data_list = response_data.get("data", [])
            
            if not data_list:
                if data_id:
                    print("没有更多数据")
                    break  # 跳出循环，因为没有更多数据了
            else:
                flat_records = []
                for entry in data_list:
                    flat_record = {
                            'create_date':entry.get('_widget_1727608931725'),
                            'createtime':entry.get("createTime"),
                            'updatetime':entry.get("updateTime"),
                            'deletetime':entry.get("deleteTime"),
                            'creator':entry.get("creator").get("name"),
                            'updater':entry.get("updater").get("name"),
                            'deleter':entry.get("deleter"),
                            'data_time':entry.get("_widget_1740715266340"),
                            'sku': entry.get("_widget_1740130266294"),
                            'g_sku': entry.get("_widget_1740130266295"),
                            'alla1': entry.get("_widget_1740130266296"),
                            'amerlife_nj':entry.get("_widget_1740130266297"),
                            'ca_1375': entry.get("_widget_1740130266298"),
                            'ga_1': entry.get("_widget_1740130266299"),
                            'hytx19': entry.get("_widget_1740130266300"),
                            'mem_1': entry.get("_widget_1740130266301"),
                            'blank': entry.get("_widget_1740130266302"),
                            'total': entry.get("_widget_1740130266303"),
                            '_id': entry.get("_id"),
                        }
                    flat_records.append(flat_record)  
                
                all_flat_records.extend(flat_records)  
                last_entry = data_list[-1] if data_list else {}
                data_id = last_entry.get("_id")

        else:
            print(f"请求失败，状态码：{response.status_code}")
            break  # 如果请求失败，也跳出循环

    # 创建 DataFrame 并返回
    if all_flat_records:
        df = pd.DataFrame(all_flat_records)  # 创建 DataFrame
        return df
    else:
        print("没有数据可以转换成 DataFrame")
        return pd.DataFrame() 


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

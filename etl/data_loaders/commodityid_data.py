import io
import pandas as pd
import requests
from datetime import datetime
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
    all_flat_records = []  # 初始化一个列表来保存所有的 flat_records

    while True:
        payload = {
            "app_id": "66f7d3ce2d1da53c87425cf5",
            "entry_id": "66f9359c06aab3c70c17e5eb",
            "data_id": data_id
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
                    now_str = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    create_date_iso = entry.get('_widget_1727572714841')
                    
                    if create_date_iso:
                        create_date = datetime.fromisoformat(create_date_iso.replace('Z', '')).strftime('%Y-%m-%d %H:%M:%S')
                    else:
                        create_date = None
                    
                    widget_array = entry.get("_widget_1727572714824", [])

                    for widget in widget_array:
                        flat_record = {
                          'commodity_id': widget.get("_widget_1727572714828"),
                          'combination_id': entry.get("_widget_1727572513948"),
                          'commodity_spu': widget.get("_widget_1727572714826"),
                          'combination_spu': entry.get("_widget_1727572513949"),
                          'commodity_name': widget.get("_widget_1727572714827"),
                          'combination_name': entry.get("_widget_1727572513956"),
                          'com_marketing_manager': entry.get("_widget_1732541928441"),
                          'commodity_num': widget.get("_widget_1727572714839"),
                          'first_level_category_name': entry.get("_widget_1727572513954"),
                          'secondary_category_name': entry.get("_widget_1727572513955"),
                          'first_level_category_code': entry.get("_widget_1728542272369"),
                          'secondary_category_code': entry.get("_widget_1728542272370"),
                          'marketing_manager': widget.get("_widget_1732541928440"),
                          'commodity_id_num': widget.get("_widget_1732541928454"),
                          'products_org': entry.get("_widget_1727572513953"),
                          'update_time': now_str
                        }
                        flat_records.append(flat_record)  # 将单个记录添加到列表中
                
                all_flat_records.extend(flat_records)  # 将当前 batch 的记录添加到总的记录中
                
                last_entry = data_list[-1] if data_list else {}
                data_id = last_entry.get("_id")
                print(data_id)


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

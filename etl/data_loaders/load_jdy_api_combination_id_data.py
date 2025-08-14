import io
import pandas as pd
import requests
import json
from datetime import datetime
if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from datetime import datetime, timedelta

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
    date_end = kwargs['execution_date'].strftime('%Y-%m-%d')
    today = datetime.now()
    date_seven_days_ago = today - timedelta(days=7)
    date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    all_flat_records = [] 
    limit=100
    while True:
        payload = {
            "app_id": "66f7d3ce2d1da53c87425cf5",
            "entry_id": "66f9359c06aab3c70c17e5eb",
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
                    
                    widget_array = entry.get("_widget_1727572714824", [])

                    for widget in widget_array:
                        flat_record = {
                            'click_on_me_to_activate':entry.get("_widget_1732541928434"),
                            'creator': entry.get("creator").get("name"),
                            'updater':entry.get("updater").get("name"),
                            'deleter':entry.get("deleter"),
                            'createtime':entry.get("createTime"),
                            'updatetime':entry.get("updateTime"),
                            'deletetime':entry.get("deleteTime"),
                            'flowstate':entry.get("flowState"),
                            'createdate': entry.get("_widget_1727572714841"),
                            'combination_id': entry.get("_widget_1727572513948"),
                            'details_commodity_id':widget.get("_widget_1727572714828"),
                            'details_commodity_spu': widget.get("_widget_1727572714826"),
                            'details_commodity_name': widget.get("_widget_1727572714827"),
                            'details_quantity_of_goods': widget.get("_widget_1727572714839"),
                            'details_first_level_category_code': widget.get("_widget_1732541928438"),
                            'details_secondary_category_code': widget.get("_widget_1732541928439"),
                            'details_first_level_category_name': widget.get("_widget_1733910160938"),
                            'details_secondary_category_name': widget.get("_widget_1733910160939"),
                            'details_project_leader': widget.get("_widget_1732541928440"),
                            'details_product_id_quantity': widget.get("_widget_1732541928454"),
                            'product_group':entry.get("_widget_1727572513953"),
                            'first_level_category_name':entry.get("_widget_1727572513954"),
                            'secondary_category_name':entry.get("_widget_1727572513955"),
                            'first_level_category_code':entry.get("_widget_1728542272369"),
                            'secondary_category_code':entry.get("_widget_1728542272370"),
                            'combination_spu':entry.get("_widget_1727572513949"),
                            'combination_name':entry.get("_widget_1727572513956"),
                            'project_leader': entry.get("_widget_1732541928441"),
                            'auxiliary_value': entry.get("_widget_1732541928448"),
                            'duplicate_removal': entry.get("_widget_1732541928453"),
                            '_id_x': entry.get("_id"),
                            '_id_y':widget.get("_id"),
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

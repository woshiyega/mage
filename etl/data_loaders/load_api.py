
import io
import pandas as pd
import requests
import json
import pytz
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
    all_flat_records = [] 
    date_end = kwargs['execution_date'].strftime('%Y-%m-%d')
    today = datetime.now()
    limit=100
    date_seven_days_ago = today - timedelta(days=7)
    date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    while True:
        payload = {
            "app_id": "66f7d3ce2d1da53c87425cf5",
            "entry_id": "66f93889d7f58af997fae938",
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
                    
                    
                    widget_array = entry.get("_widget_1727608931726", [])

                    for widget in widget_array:
                        flat_record = {
                            'create_date':entry.get('_widget_1727608931725'),
                            'createtime':entry.get("createTime"),
                            'updatetime':entry.get("updateTime"),
                            'deletetime':entry.get("deleteTime"),
                            'creator':entry.get("creator").get("name"),
                            'updater':entry.get("updater").get("name"),
                            'deleter':entry.get("deleter"),
                            'flowstate':entry.get("flowState"),
                            'document_serial_number': entry.get("_widget_1728544722860"),
                            'msku': widget.get("_widget_1727608931728"),
                            'product_id_combination_id': widget.get("_widget_1727608931729"),
                            'shipment_sku_transitional_period_only':widget.get("_widget_1733899422669"),
                            'number_of_skus_shipped_transitional_period_only': widget.get("_widget_1737106231505"),
                            'secondary_category_name': widget.get("_widget_1727572513955"),
                            'spu': widget.get("_widget_1732525718394"),
                            'product_name': widget.get("_widget_1732525718395"),
                            'product_id_combination_id_verification': widget.get("_widget_1732521792806"),
                            'platform_code': widget.get("_widget_1736907926459"),
                            'platform_code_y': widget.get("_widget_1736907926460"),
                            'platform': widget.get("_widget_1732521792801"),
                            'platform_code_automatic': widget.get("_widget_1732521792800"),
                            'shop': widget.get("_widget_1732521792802"),
                            'shop_code':widget.get("_widget_1732521792803"),
                            'site':widget.get("_widget_1732521792804"),
                            'site_code':widget.get("_widget_1732521792805"),
                            'repeat':entry.get("_widget_1737691819021"),
                            'spu_linkage':widget.get("_widget_1737691196665"),
                            'name_linkage':widget.get("_widget_1737691196666"),
                            'default_value':widget.get("_widget_1732527185095"),
                            'project_leader': entry.get("_widget_1732523034624"),
                            'msku_manager': entry.get("_widget_1732523034625"),
                            'duplicate_removal': entry.get("_widget_1732527623500"),
                            '_id_x': entry.get("_id"),
                            '_id_y':widget.get("_id"),
                        }
                        flat_records.append(flat_record)  # 将单个记录添加到列表中
                
                all_flat_records.extend(flat_records)  # 将当前 batch 的记录添加到总的记录中
                for record in all_flat_records:
                    if 'flowstate' in record:
                            record['flowstate'] = str(record['flowstate'])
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

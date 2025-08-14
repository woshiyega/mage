import io
import pandas as pd
import requests
import json
from datetime import datetime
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
   
    
    data_id = None
    all_flat_records = []
    while True:
        payload = {
            "app_id": "66f7d3ce2d1da53c87425cf5",
            "entry_id": "675a3cca8b85146d8e57c34a",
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
                    
                    flat_record = {
                            'commodity_spu': entry.get("_widget_1733967050531"),
                            'commodity_id': entry.get("_widget_1733967050532"),
                            'commodity_name': entry.get("_widget_1733967050533"),
                            'marketing_manager': entry.get("_widget_1733967050534"),
                            'secondary_marketing_manager': entry.get("_widget_1733967050535"),
                            'products_org': entry.get("_widget_1733967050536"),
                            'first_level_category_name': entry.get("_widget_1733967050537"),
                            'secondary_category_name': entry.get("_widget_1733967050538"),
                            'seasonal': entry.get("_widget_1733967050539"),
                            'Involving_general_components': entry.get("_widget_1733967050540"),
                            'accessory_products': entry.get("_widget_1733967050541"),
                            'complex_matching': entry.get("_widget_1733967050542"),
                            'shipping_plan_code': entry.get("_widget_1733967050543"),
                            'products_spu': entry.get("_widget_1733967050544"),
                            'products_sku': entry.get("_widget_1733967050545"),
                            'products_name': entry.get("_widget_1733967050546"),
                            'products_num': entry.get("_widget_1733967050547"),
                            'shipment_sku1': entry.get("_widget_1733967050548"),
                            'shipment_sku2': entry.get("_widget_1733967050549"),
                            'shipment_sku3': entry.get("_widget_1733967050550"),
                            'shipment_sku4': entry.get("_widget_1733967050551"),
                            'shipment_sku5': entry.get("_widget_1733967050552"),
                            'shipment_sku6': entry.get("_widget_1733967050553"),
                            'stop_using': entry.get("_widget_1733967050554"),
                            'original_sku': entry.get("_widget_1733967050555"),
                            'original_sku_suffix1': entry.get("_widget_1733967050556"),
                            'original_sku_suffix2': entry.get("_widget_1733967050557"),
                            'original_sku_suffix3': entry.get("_widget_1733967050558"),
                            'experimental_version_sku': entry.get("_widget_1733967050559"),
                            'products_sku2': entry.get("_widget_1733967050560"),
                            'supplier_product_sku1': entry.get("_widget_1733967050561"),
                            'supplier_product_sku2': entry.get("_widget_1733967050562"),
                            'supplier_product_sku3': entry.get("_widget_1733967050563"),
                            'updateTime': entry.get("updateTime"),
                            '_id':entry.get("_id"),
                    }
                    flat_records.append(flat_record)  # 将单个记录添加到列表中
                
                all_flat_records.extend(flat_records)  # 将当前 batch 的记录添加到总的记录中
                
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
        return pd.DataFrame()  # 返回一个空的 DataFrame

@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

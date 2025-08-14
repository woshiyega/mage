if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from etl.utils.jdy_api_wrapper import load_entry_datalist
import pandas as pd
import json
from datetime import datetime, timedelta

@transformer
def transform(data, data_2, *args, **kwargs):
    """
    Template code for a transformer block.

    Add more parameters to this function if this block has multiple parent blocks.
    There should be one parameter for each output variable from each parent block.

    Args:
        data: The output from the upstream parent block
        args: The output from any additional upstream blocks (if applicable)

    Returns:
        Anything (e.g. data frame, dictionary, array, int, str, etc.)
    """
    # Specify your transformation logic here

    widgets_name = data_2[['widgetName', 'label']].set_index('widgetName').to_dict()['label']
    kwarg_logger = kwargs.get('logger')
    date_end = kwargs['execution_date'].strftime('%Y-%m-%d')
    today = datetime.now()
    date_seven_days_ago = today - timedelta(days=1)
    date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    app_id, entry_id = data.iloc[0]['app_id'], data.iloc[0]['entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)
    if data_o is None:
        return {}
    data_o.rename(columns=widgets_name, inplace=True)
    data_o.rename(columns={
     '虚拟产品SKU':'virtual_product_sku',
     '商品SPU':'commodity_spu',
     'SPU等级':'spu_level',
     'SPU产出等级':'spu_out_put_level',
     '商品ID':'product_id',
     '商品名称':'commodity_name',
     'ID等级':'id_level',
     '项目负责人':'project_manager',
     '商品负责人':'commodity_manager',
     '复杂匹配':'complex_matching',
     '配件商品':'accessory_products',
     '季节性':'seasonality',
     '产品组':'product_group',
     '一级品类':'first_category',
     '二级品类':'second_category',
     '发货方案数量':'shipping_plan_quantity',
     '当前备货方案':'current_inventory_plan',
     '方案状态':'inventory_status',
     '方案排序':'plan_rank',
     '发货方案编码':'shipping_plan_code',
     '产品SPU':'product_spu',
     '产品SKU':'product_sku',
     '产品名称':'product_name',
     '产品数量':'product_quantity',
     '供应商编码':'supplier_code',
     '供应商名称':'supplier_name',
     '锁定发货SKU':'sku',
     '待处理发货SKU1':'sku1',
     '待处理发货SKU2':'sku2',
     '待处理发货SKU3':'sku3',
     '总在采':'in_collection',
     '总在途':'on_the_way',
     '总在仓':'in_warehouse',
     '总库存':'total_inventory',
     '方案库存':'plan_inventory',
     '模糊搜索':'fuzzy_search',
     'SKU共用方案数':'sku_sharing_plan_num',
     '国家':'country'

    }, inplace=True)
    for col in ['Customer Complaint Group QR Code']:
        if col in data_o.columns:
            data_o[col] = data_o[col].apply(lambda x: json.dumps(x) if pd.notna(x) else x)
    data_o.columns = [c.replace(' ','_').replace('(','_').replace(')', '').lower() for c in data_o.columns]
    return data_o


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

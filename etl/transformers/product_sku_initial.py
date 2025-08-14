if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from etl.utils.jdy_api_wrapper import load_entry_datalist
import pandas as pd
import json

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

    kwarg_logger = kwargs.get('logger')
    date_end = kwargs['execution_date'].strftime('%Y-%m-%d')
    date_start = '2024-01-01'
    data = data.set_index('name')
    app_id, entry_id = data.loc['产品SKU-期初', 'app_id'], data.loc['产品SKU-期初', 'entry_id']
    data_2=data_2[data_2['entry_id'] == entry_id]
    widgets_name = data_2[['widgetName', 'label']].set_index('widgetName').to_dict()['label']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)
    data_o = data_o.rename(columns=widgets_name)
    print(data_o)
    data_o.rename(columns={'产品SKU':'product_sku',
                           '产品名称':'product_name',
                           '产品SPU':'product_spu',
                           '停用':'stop',
                           '二级品类编码':'second level category code',
                           '产品组':'product_group',
                           '一级品类编码':'first level category code',
                           '一级品类名称':'first level category name',
                           '二级品类名称':'second level category name',
                           '产品负责人':'product manager',
                           '旧SPU':'old_spu',
                           '旧SKU1':'old_sku1',
                           '旧SKU2':'old_sku2',
                           '营销负责人':'marketing_leader',
                           '产品SPU名称':'product_spu_name',
                           '备注':'comment',
                           '发货SKU1':'shipment_sku1',
                           '发货SKU2':'shipment_sku2',
                           '发货SKU3':'shipment_sku3',
                           '发货SKU4':'shipment_sku4',
                           '发货SKU5':'shipment_sku5',
                           '发货SKU6':'shipment_sku6',
                           '原始SKU':'origin_sku',
                           '原始SKU+尾缀1':'origin_sku_suffix1',
                           '原始SKU+尾缀2':'origin_sku_suffix2',
                           '原始SKU+尾缀3':'origin_sku_suffix3',
                           '实验版SKU':'Experimental SKU',
                           '*产品SKU*':'product_sku_sp',
                           '供应商+产品SKU1':'supplier product sku1',
                           '供应商+产品SKU2':'supplier product sku2',
                           '供应商+产品SKU3':'supplier product sku3'
                           },inplace=True)
    data_o.columns = [c.replace(' ','_').lower() for c in data_o.columns]
    for c in ['createtime', 'updatetime', 'deletetime']:
        data_o[c] = pd.to_datetime(data_o[c])
        data_o.columns = [c.replace(' ','_').lower() for c in data_o.columns]

    columns_to_convert = ['product_manager','marketing_leader']
    for col in columns_to_convert:
        if col in data_o.columns:
             data_o[col] = data_o[col].apply(lambda x: json.dumps(x) if isinstance(x, dict) else str(x) if pd.notna(x) else x)
    

    return data_o
    


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

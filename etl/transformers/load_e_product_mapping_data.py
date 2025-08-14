if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from etl.utils.jdy_api_wrapper import load_entry_datalist
import pandas as pd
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
    date_seven_days_ago = today - timedelta(days=0)
    date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    app_id, entry_id = data.iloc[0]['app_id'], data.iloc[0]['entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)
    if data_o is None:
        return {}
    data_o.rename(columns=widgets_name, inplace=True)
    data_o.rename(columns={'创建日期':'msku_create_date',
                           '平台':'platform',
                           '店铺':'shop',
                           '站点':'site',
                           '类型':'product_type',
                           '商品ID/组合ID':'products_id',
                           '商品SPU':'spu',
                           '商品名称':'products_name',
                           '款型等级':'style_level',
                           '项目负责人':'project_leader',
                           '商品负责人':'commodity_manager',
                           'MSKU负责人':'msku_manager',
                           '发货SKU':'shipment_sku',
                           '产发货SKU数量':'quantity_of_shipped_sku_items',
                           '产品组':'products_org',
                           '一级品类':'first_level_category_name',
                           '二级品类':'secondary_category_name',
                           '季节性':'seasonal',
                           '配件商品':'accessory_products',
                           '平台代码':'platform_code',
                           '':''
    }, inplace=True)
    data_o.columns = [c.replace(' ','_').replace('(','_').replace(')', '').lower() for c in data_o.columns]
    return data_o


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

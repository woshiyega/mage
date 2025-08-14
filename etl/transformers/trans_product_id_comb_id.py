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
     '组合ID':'combination_id',
     '商品ID':'commodity_id',
     '组合SPU':'combination_spu',
     '组合名称':'combination_name',
     '营销负责人':'marketing_manager',
     '二级营销负责人':'second_level_marketing_manager',
     '配件商品':'accessory_products',
     '复杂匹配':'complex_matching',
     '产品组':'product_group',
     '一级品类名称':'first_category_name',
     '二级品类名称':'second_category_name',
     '季节性':'seasonal',
     '商品SPU':'commodity_spu',
     '商品数量':'commodity_quantity',
     '商品名称':'commodity_name',
     '停用':'is_stop',
     '款型等级':'style_level',
     '分配比例':'share_rate'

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

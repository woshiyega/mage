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
    date_seven_days_ago = today - timedelta(days=7)
    date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    app_id, entry_id = data.iloc[0]['app_id'], data.iloc[0]['entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)
    if data_o is None:
        return {}
    data_o.rename(columns=widgets_name, inplace=True)
    data_o.rename(columns={'产品SKU':'Product SKU',
                           '是否在G+新增':'Added in G',
                           '供应商编码':'Supplier Code',
                           '虚拟产品SKU':'Virtual Product SKU',
                           '供应商名称':'Supplier name',
                           '产品名称':'Product name',
                           '产品SPU':'Product spu',
                           '产品组':'Product Group',
                           '一级品类名称':'first_level_category_name',
                           '二级品类名称':'secondary_category_name',
                           '一级品类编码':'first_level_category_code',
                           '二级品类编码':'secondary_category_code',
                           '停用':'Disable',
                           '备注':'Remark',
                           '发货SKU1':'Shipping SKU1',
                           '发货SKU2':'Shipping SKU2',
                           '发货SKU3':'Shipping SKU3',
                           '发货SKU4':'Shipping SKU4',
    }, inplace=True)
    
    for col in ['产品负责人','营销负责人']:
        if col in data_o.columns:
            data_o.drop(columns=col, inplace=True)
    data_o.columns = [c.replace(' ','_').replace('(','_').replace(')', '').lower() for c in data_o.columns]
    return data_o


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

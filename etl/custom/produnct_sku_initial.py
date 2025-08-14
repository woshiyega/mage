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
    # data_o.rename(columns={'产品组':'product group',
    #                        '一级品类编码':'First level category code',
    #                        '一级品类名称':'First level category name',
    #                        '一级品类编码+名称':'First level category code name',
    #                        '二级品类编码':'Secondary Category Code',
    #                        '二级品类名称':'Secondary category name',
    #                        '二级品类编码+名称':'Secondary category code name',
    #                        '类目代码':'Category code',
    #                        '季节性':'seasonal'
    #                        },inplace=True)
    # data_o.columns = [c.replace(' ','_').lower() for c in data_o.columns]
    # for c in ['createtime', 'updatetime', 'deletetime']:
    #     data_o[c] = pd.to_datetime(data_o[c])
    return data_o

@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

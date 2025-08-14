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
    subform_dfs = []
    for index, row in data_o.iterrows():
        subform_data = row['_widget_1728151785539']
        if subform_data:
            subform_df = pd.DataFrame(subform_data)
            subform_df = subform_df.rename(columns=widgets_name)
            subform_df['主记录_id'] = row['_id']
            subform_dfs.append(subform_df)

    subform_result = pd.concat(subform_dfs, axis=0)
    data_o = data_o.drop('_widget_1728151785539', axis=1)
    data_o.rename(columns=widgets_name, inplace=True)
    data_o = pd.merge(data_o, subform_result, left_on='_id', right_on='主记录_id', how='left')
    data_o = data_o.drop('主记录_id', axis=1)
    data_o = data_o.drop('发起人', axis=1)
    data_o = data_o.drop('项目负责人', axis=1)
    data_o.rename(columns={'单据流水号':'Document serial number',
                           '创建时间':'createdate',
                           'SPU-修改后':'SPU Modified',
                           '商品ID/组合ID':'Product ID Combination ID',
                           '名称-修改后':'Name Modified',
                           '项目负责人-修改后':'Project Leader Revised',
                           '商品负责人-修改后':'commodity Manager Modified',
                           '停用-修改后':'Discontinued Modified',
                           '复杂匹配':'complex matching',
                           '产品负责人-修改后':'Product Manager Modified',
                           '原因备注':'Reason remarks',
                           'SPU-修改前':'SPU before modification',
                           '名称-修改前':'Name Before modification',
                           '项目负责人-修改前':'Project Leader Before Modification',
                           '商品负责人-修改前':'Product Manager Before Modification',
                           }, inplace=True)
    data_o.columns = [c.replace(' ','_').replace('(','_').replace(')', '').lower() for c in data_o.columns]
    return data_o


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

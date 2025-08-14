if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from etl.utils.jdy_api_wrapper import load_entry_datalist
import pandas as pd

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
    date_start = '2024-01-01'
    app_id, entry_id = data.iloc[0]['app_id'], data.iloc[0]['entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)
    subform_dfs = []
    for index, row in data_o.iterrows():
        subform_data = row['_widget_1727572714824']
        if subform_data:
            subform_df = pd.DataFrame(subform_data)
            subform_df = subform_df.rename(columns=widgets_name)
            subform_df['主记录_id'] = row['_id']
            subform_dfs.append(subform_df)
    subform_result = pd.concat(subform_dfs, axis=0)
    data_o = data_o.drop('_widget_1727572714824', axis=1)
    data_o = data_o.drop('_widget_1728542110998', axis=1)
    data_o.rename(columns=widgets_name, inplace=True)
    data_o = pd.merge(data_o, subform_result, left_on='_id', right_on='主记录_id', how='left')
    data_o = data_o.drop('主记录_id', axis=1)
    data_o.rename(columns={'点我激活':'Click on me to activate',
                           '创建人':'founder',
                           '创建日期':'createdate',
                           '组合ID':'Combination ID',
                           '选择-组合品类':'Select Combination Category',
                           '产品组':'product group',
                           '一级品类名称_x':'First level category name',
                           '二级品类名称_x':'Secondary category name',
                           '一级品类编码_x':'First level category code',
                           '二级品类编码_x':'Secondary category code',
                           '组合SPU':'Combination SPU',
                           '组合名称':'Combination Name',
                           '项目负责人_x':'Project Leader',
                           '辅助值':'Auxiliary value',
                           '去重':'duplicate removal',
                           }, inplace=True)
    for c in ['createTime', 'updateTime', 'deleteTime']:
        data_o[c] = pd.to_datetime(data_o[c])
    data_o.columns = [c.replace(' ','_').replace('(','_').replace(')', '').lower() for c in data_o.columns]
    return data_o


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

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
    date_seven_days_ago = today - timedelta(days=7)
    #date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    date_start = '2024-01-01'
    app_id, entry_id = data.iloc[0]['app_id'], data.iloc[0]['entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)
    if data_o is None:
        return {}
    subform_dfs = []
    for index, row in data_o.iterrows():
        subform_data = row['_widget_1736929476383']
        if subform_data:
            subform_df = pd.DataFrame(subform_data)
            subform_df = subform_df.rename(columns=widgets_name)
            subform_df['主记录_id'] = row['_id']
            subform_dfs.append(subform_df)

    subform_result = pd.concat(subform_dfs, axis=0)

    data_o = data_o.drop('_widget_1736929476383', axis=1)
    data_o.rename(columns=widgets_name, inplace=True)
    data_o = pd.merge(data_o, subform_result, left_on='_id', right_on='主记录_id', how='left')
    data_o = data_o.drop('主记录_id', axis=1)
    data_o.rename(columns={'更新时间':'update',
                           '商品SPU':'Product SPU',
                           '款型等级':'Style level',
                           '更新人':'Update person',
                           '项目负责人':'project leader',
                           '备注':'notes'
                           }, inplace=True)
    kwarg_logger.info(data_o.columns)
    data_o.columns = [c.replace(' ','_').replace('(','_').replace(')', '').lower() for c in data_o.columns]
    for c in ['createtime', 'updatetime', 'deletetime','update']:
        data_o[c] = pd.to_datetime(data_o[c])
    columns_to_convert = ['update_person']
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

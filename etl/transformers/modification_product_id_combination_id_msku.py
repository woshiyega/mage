from etl.utils.jdy_api_wrapper import load_entry_datalist
import pandas as pd
import json
if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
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
    data = data.set_index('name')
    app_id, entry_id = data.loc['修改-【商品ID/组合ID-MSKU】', 'app_id'], data.loc['修改-【商品ID/组合ID-MSKU】', 'entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)#, run_limit=3)

    subform_dfs = []
    if data_o is None:
        return {}
    for index, row in data_o.iterrows():
        subform_data = row['_widget_1727608931726']
        if subform_data:
            subform_df = pd.DataFrame(subform_data)
            subform_df = subform_df.rename(columns=widgets_name)
            subform_df['主记录_id'] = row['_id']
            subform_dfs.append(subform_df)

    subform_result = pd.concat(subform_dfs, axis=0)

    data_o = data_o.drop('_widget_1727608931726', axis=1)
    data_o.rename(columns=widgets_name,inplace=True)
    data_o.columns = [c.replace(' ', '_').lower() for c in data_o.columns]
    print(data_o.columns)
    # 将明细数据合并到主表数据
    data_o = pd.merge(data_o, subform_result, left_on='_id', right_on='主记录_id', how='left')
    data_o = data_o.drop('主记录_id', axis=1)
    data_o.rename(columns={'更新日期':'update',
                           '单据流水号':'Document serial number',
                           '申请人':'applicant',
                           '平台代码':'platform_code',
                           '项目负责人_x':'project_leader_json',
                           '平台':'platform',
                           '修改前-商品ID/组合ID':'Before modification Product ID Combination ID',
                           '修改后-商品ID/组合ID':'Modified Product ID Combination ID',
                           '修改后-MSKU负责人':'Modified MSKU Manager',
                           '项目负责人_y':'project_leader',
                           '商品SPU':'Product spu',
                           '商品名称':'Product name',
                           '修改后-发货SKU（仅过渡期）':'Modified Shipping SKU transitional period only',
                           '修改后-发货SKU数量（仅过渡期）':'Modified Number of SKUs shipped transitional period only',
                           '修改原因':'Reason for modification',
                           '商品SPU-联动':'Product SPU Linkage',
                           '商品名称-联动':'Product Name Linkage',
                           '项目负责人-联动':'Project Manager Linkage'
                           },inplace=True)
    data_o.columns = [c.replace(' ','_').lower() for c in data_o.columns]
    columns_to_convert = ['applicant', 'project_leader_json']
    for col in columns_to_convert:
        if col in data_o.columns:
            data_o[col] = data_o[col].apply(lambda x: json.dumps(x) if pd.notna(x) else x)
    
    return data_o


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

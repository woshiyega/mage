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
    date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    #date_start = '2024-01-01'
    app_id, entry_id = data.iloc[0]['app_id'], data.iloc[0]['entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)
    subform_dfs = []
    if data_o is None:
        return {}
    for index, row in data_o.iterrows():
        subform_data = row['_widget_1727572714824']
        if subform_data:
            subform_df = pd.DataFrame(subform_data)
            subform_df = subform_df.rename(columns=widgets_name)
            subform_df['主记录_id'] = row['_id']
            subform_dfs.append(subform_df)

    subform_result = pd.concat(subform_dfs, axis=0)

    data_o = data_o.drop('_widget_1727572714824', axis=1)
    data_o = data_o.rename(columns=widgets_name)
    data_o = pd.merge(data_o, subform_result, left_on='_id', right_on='主记录_id', how='left')
    data_o = data_o.drop('主记录_id', axis=1)
    data_o.rename(columns=widgets_name, inplace=True)
    for col in ['营销负责人_y','产品负责人_y','产品负责人._y','产品负责人._y','营销负责人._y','产品负责人_x','营销负责人_x']:
        if col in data_o.columns:
            data_o = data_o.drop(col, axis=1)
    data_o.rename(columns={'点我激活':'click_on_me_to_activate',
                           '二级品类名称+编码':'secondary_category_name_code',
                           '配件商品':'accessory_products',
                           '营销是否接受':'Marketing Acceptance',
                           '是否映射原商品ID':'Mapping to the Original Product ID',
                           '商品SPU':'goods spu',
                           '商品名称':'goods name',
                           '备注':'Remark',
                           '选择-商品ID':'Select Product ID',
                           '商品ID':'goods id',
                           '发货方案序号':'Delivery Plan Number',
                           '创建日期':'create_date',
                           '单据流水号':'Document Serial Number',
                           '产品组':'product_group',
                           '一级品类名称':'first_level_category_name',
                           '二级品类名称':'secondary_category_name',
                           '一级品类编码':'first_level_category_code',
                           '二级品类编码':'secondary_category_code',
                           '发货方案编码':'Delivery Plan Code',
                           '商品ID-辅助-原':'Product ID Support Original',
                           '商品SPU-辅助-原':'Product spu Support Original',
                           '商品SPU-辅助-新':'Product SPU Support New',
                           '产品负责人._x':'Product Manager',
                           '发货方案+商品ID去重':'Deduplicate Delivery Plan and Product ID',
                           '营销负责人._x':'Marketing Manager',
                           '默认值':'default_value',
                           '联动值':'linkage_value',
                           '聚合表去重联动校验':'aggregation_table_deduplication_linkage_verification',
                           '历史多供拆分':'Split of Historical Excess Supply',
                           '虚拟产品SKU':'SKU for Virtual Product',
                           '产品SPU':'product_spu',
                           '产品SKU':'product_sku',
                           '产品名称':'product_name',
                           '产品数量':'product_quantity',
                           '产品SKU*数量':'product_sku_quantity',
                           '序号':'Serial Number',
                           '随机码':'RANDOMIZATION CODE',
                           '随机码集合':'Random code set',
                           '总行数':'total',
                           '发货方案-虚拟产品SKU-去重*':'Delivery Plan Virtual Product SKU Deduplicated',
                           '发货方案+商品ID去重*':'Deduplicate Delivery Plan and Product ID'
    }, inplace=True)
    data_o.columns = [c.replace(' ','_').replace('(','_').replace(')', '').lower() for c in data_o.columns]
    data_o.columns = [c.replace(' ','_').lower() for c in data_o.columns]
    columns_to_convert = ['marketing_acceptance', 'select_product_id',
                          'click_on_me_to_activate','split_of_historical_excess_supply']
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

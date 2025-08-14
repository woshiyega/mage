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

    kwarg_logger = kwargs.get('logger')
    date_end = kwargs['execution_date'].strftime('%Y-%m-%d')
    today = datetime.now()
    date_seven_days_ago = today - timedelta(days=7)
    #date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    date_start='2024-01-01'
    data = data.set_index('name')
    app_id, entry_id = data.loc['商品输出【一对多/映射原商品ID】', 'app_id'], data.loc['商品输出【一对多/映射原商品ID】', 'entry_id']
    data_2=data_2[data_2['entry_id'] == entry_id]
    widgets_name = data_2[['widgetName', 'label']].set_index('widgetName').to_dict()['label']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)#, run_limit=3)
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
    data_o.columns = [c.replace(' ', '_').lower() for c in data_o.columns]

    # 将明细数据合并到主表数据
    data_o = pd.merge(data_o, subform_result, left_on='_id', right_on='主记录_id', how='left')
    data_o = data_o.drop('主记录_id', axis=1)
    data_o.rename(columns={'刷新':'Refresh',
                          '点我激活':'Click on me to activate',
                          '二级品类名称+编码':'Secondary category name code',
                          '配件商品':'accessory products',
                          '营销是否接受':'Marketing acceptance',
                          '是否映射原商品id':'Whether to map the original product ID',
                          '商品spu':'commodity SPU',
                          '商品名称':'commodity name',
                          '备注':'remark',
                          '选择-商品id':'Select commodity ID',
                          '商品id':'commodity ID',
                          '发货方案序号':'Shipping plan serial number',
                          '创建日期':'createdate',
                          '单据流水号':'Document Serial Number',
                          '产品组':'Product group',
                          '一级品类名称':'First level category name',
                          '二级品类名称':'Secondary category name',
                          '一级品类编码':'First level category code',
                          '二级品类编码':'Secondary Category Code',
                          '发货方案编码':'Shipping Plan Code',
                          '发货方案-产品sku':'Shipping Plan Product SKU',
						  '产品负责人_x':'details Product Owner usergroup',
						  '营销负责人_x':'details Head of Marketing usergroup',
						  '商品id-辅助-原':'commodity ID Auxiliary Original',
						  '商品spu-辅助-原':'commodity SPU Auxiliary Original',
						  '商品spu-辅助-新':'Merchandise SPU auxiliary new',
						  '发货方案+商品id去重':'Shipping plan De duplication of product IDs',
						  '产品负责人._x':'Product Owner',
                          '营销负责人._x':'Head of Marketing',
						  '默认值':'Default value',
                          '联动值':'Linkage value',
                          '聚合表去重联动校验':'Aggregation table deduplication linkage verification',
						  '产品SPU':'Product SPU',
						  '产品名称':'Product name',
						  '产品数量':'Product quantity',
						  '产品SKU*数量':'Product SKU Quantity',
						  '营销负责人_y':'Head of Marketing usergroup',
                          '产品负责人_y':'Product Owner usergroup',
						  '产品负责人._y':'details Product Owner',
                          '营销负责人._y':'details Head of Marketing'
                          },inplace=True)
    data_o.columns = [c.replace(' ','_').lower() for c in data_o.columns]
    print(data_o.columns)
    columns_to_convert = ['details_product_owner_usergroup', 'details_head_of_marketing_usergroup',
                          'head_of_marketing_usergroup','product_owner_usergroup','refresh','selection_product_category',
                          'click_on_me_to_activate','select_product_id']
    for col in columns_to_convert:
        if col in data_o.columns:
             data_o[col] = data_o[col].apply(lambda x: json.dumps(x) if isinstance(x, dict) else str(x) if pd.notna(x) else x)
    data_o.rename(columns={'after_importing_the_product,_change_the_formula_for_spu': 'after_importing_the_product'}, inplace=True)

    return data_o



@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

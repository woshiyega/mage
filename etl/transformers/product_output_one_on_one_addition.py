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
    kwarg_logger = kwargs.get('logger')
    date_end = kwargs['execution_date'].strftime('%Y-%m-%d')
    today = datetime.now()
    date_seven_days_ago = today - timedelta(days=7)
    date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    data = data.set_index('name')
    app_id, entry_id = data.loc['商品输出【一对一新增】', 'app_id'], data.loc['商品输出【一对一新增】', 'entry_id']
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
    data_o = pd.merge(data_o, subform_result, left_on='_id', right_on='主记录_id', how='left')
    data_o = data_o.drop('主记录_id', axis=1)
    data_o.rename(columns={'刷新':'Refresh',
                          '临时激活':'Temporary activation',
                          '创建日期':'createdate',
                          '单据流水号':'Document serial number',
                          '点我激活':'Click on me to activate',
                          '产品SKU':'Product SKU',
                          '发货SKU1':'Shipment SKU1',
                          '发货SKU2':'Shipment SKU2',
                          '发货SKU3':'Shipment SKU3',
                          '发货SKU4':'Shipment SKU4',
                          '发货SKU5':'Shipment SKU5',
                          '发货SKU6':'Shipment SKU6',
                          '产品名称':'product name',
                          '产品SPU':'Product SPU',
                          '旧SPU':'Old SPU',
                          '产品SPU名称':'Product SPU Name',
                          '营销负责人_y':'Marketing Leader y',
                          '产品负责人':'Product Owner y',
                          '商品ID':'commodity ID',
                          '商品名称':'commodity name',
                          '选择-商品SPU':'Select commodity SPU',
                          '商品SPU':'commodity SPU',
                          '配件商品':'Accessory products',
                          '输出说明':'Output Specifications',
                          '营销是否接受':'Does marketing accept it',
                          '不接受原因':'Reason not accepted',
                          '商品尺寸-长(cm)':'Product Size Length',
                          '商品尺寸-宽(cm)':'Product Size Width',
                          '商品尺寸-高(cm)':'Product Size Height',
                          '商品净重(g)':'Net weight of the product',
                          '商品毛重(g)':'Gross weight of the product',
                          '发货方案编码':'Shipping Plan Code',
                          '序号':'Serial Number',
                          '发货方案-新SKU':'Shipping Plan New SKU',
                          '发货方案-发货SKU1':'Shipping Plan Shipping SKU1',
                          '发货方案-发货SKU2':'Shipping Plan Shipping SKU2',
                          '发货方案-发货SKU3':'Shipping Plan Shipping SKU3',
                          '发货方案-发货SKU4':'Shipping Plan Shipping SKU4',
                          '发货方案-发货SKU5':'Shipping Plan Shipping SKU5',
                          '发货方案-发货SKU6':'Shipping Plan Shipping SKU6',
                          '产品数量':'Product quantity',
                          '随机码':'RANDOMIZATION CODE',
                          '产品组':'product group',
                          '一级品类编码':'First level category code',
                          '一级品类名称':'First level category name',
                          '二级品类编码':'Secondary Category Code',
                          '二级品类名称':'Secondary category name',
                          '默认值':'Default value',
                          '方案次数联动值':'Linkage value of scheme frequency',
                          '发货方案序号':'Delivery Plan Number',
                          '聚合表去重联动校验':'Aggregation table deduplication linkage verification',
                          '删除':'is_delete',
                          '营销负责人.':'Marketing Manager',
                          '产品负责人.':'Product Manager',
                          '营销负责人_x':'Marketing Leader x',
                          '随机码集合':'Random code set',
                          },inplace=True)
    data_o.columns = [c.replace(' ','_').lower() for c in data_o.columns]
    columns_to_convert = ['refresh', 'temporary_activation',
                          'click_on_me_to_activate','marketing_leader_y','product_owner_y','select_commodity_spu',
                          'accessory_products','marketing_leader_x']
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

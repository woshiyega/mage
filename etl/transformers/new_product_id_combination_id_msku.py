from etl.utils.jdy_api_wrapper import load_entry_datalist
import pandas as pd
import json
if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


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
    data_2 = data_2[data_2['entry_id'] == '66f93889d7f58af997fae938']
    widgets_name = data_2[['widgetName', 'label']].set_index('widgetName').to_dict()['label']
    print(widgets_name)
    kwarg_logger = kwargs.get('logger')
    date_end = kwargs['execution_date'].strftime('%Y-%m-%d')
    date_start = '2024-01-01'
    data = data.set_index('name')
    app_id, entry_id = data.loc['新增-【商品ID/组合ID-MSKU】', 'app_id'], data.loc['新增-【商品ID/组合ID-MSKU】', 'entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)#, run_limit=3)
    subform_dfs = []
    for index, row in data_o.iterrows():
        subform_data = row['_widget_1727608931726']
        if subform_data:
            subform_df = pd.DataFrame(subform_data)
            subform_df = subform_df.rename(columns=widgets_name)
            subform_df['主记录_id'] = row['_id']
            subform_dfs.append(subform_df)

    subform_result = pd.concat(subform_dfs, axis=0)

    data_o = data_o.drop('_widget_1727608931726', axis=1)
    data_o = data_o.rename(columns=widgets_name)

    # 将明细数据合并到主表数据
    data_o = pd.merge(data_o, subform_result, left_on='_id', right_on='主记录_id', how='left')
    data_o = data_o.drop('主记录_id', axis=1)
    
    data_o=data_o.rename(columns={
                          '创建日期':'createdate',
                          '更新日期':'update',
                          '单据流水号':'document_serial_number',
                          '项目负责人':'project_leader_json',
                          '申请人':'applicant',
                          '项目负责人.':'project_leader',
                          'MSKU负责人':'msku_manager y',
                          'MSKU负责人.':'msku_manager',
                          '去重':'duplicate_removal',
                          '商品ID/组合ID':'product_id_combination_id',
                          '发货SKU（仅过渡期）':'shipment_sku_transitional_period_only',
                          '发货SKU数量（仅过渡期）':'number_of_skus_shipped_transitional_period_only',
                          '名称':'product_name',
                          '商品ID/组合ID-校验':'product_id_combination_id_verification',
                          '平台代码':'platform_code',
                          '平台代码*':'platform_code_y',
                          '平台':'platform',
                          '平台代码-自动':'platform_code_automatic',
                          '店铺':'shop',
                          '店铺代码':'shop_code',
                          '站点':'site',
                          '站点代码':'site_code',
                          '默认值':'default_value',
                          '去重-联动':'de_duplication_linkage',
                          '_widget_1737691819021':'repeat',
                          '_widget_1737691196665':'SPU Linkage',
                          '_widget_1737691196666':'Name Linkage'
                          })
    data_o.columns = [c.replace(' ','_').lower() for c in data_o.columns]
    for c in ['createtime', 'updatetime', 'deletetime']:
        data_o[c] = pd.to_datetime(data_o[c])
    columns_to_convert = ['msku_manager_y', 'project_leader_json']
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

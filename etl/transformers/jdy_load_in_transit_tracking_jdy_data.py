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
    date_seven_days_ago = today - timedelta(days=1)
    date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    app_id, entry_id = data.iloc[0]['app_id'], data.iloc[0]['entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)
    if data_o is None:
        return {}
    data_o.rename(columns=widgets_name, inplace=True)
    data_o.rename(columns={'序号':'serial_number',
                           '集装箱号':'container_number',
                           '供应商':'supplier',
                           '启运港':'port_of_departure',
                           '目的港':'port_of_destination',
                           '目的仓':'destination_warehouse',
                           '柜型':'container_type',
                           '承运商':'carrier',
                           '送仓承运商':'warehouse_delivery_carrier',
                           '实际提货':'actual_pickup',
                           '标准预计送仓1':'standard_estimated_warehouse_delivery1',
                           '轨迹预计送仓':'tracked_estimated_warehouse_delivery',
                           '确认送仓':'confirmed_warehouse_delivery',
                           '实际送仓':'actual_warehouse_delivery',
                           '预计上架':'estimated_shelving',
                           '实际上架1':'actual_shelving1',
                           '状态':'status',
                           '产品名称':'product_name',
                           '箱数':'number_of_boxes',
                           '件数':'number_of_pieces',
                           '单价':'price',
                           '总金额（$）':'total_amount',
                           '总体积(m³)':'total_volume',
                           '总净重（kg)':'total_net_weight',
                           '总毛重(kg)':'total_gross_weight',
                           '实际到仓':'actual_warehouse_arrival',
                           '到仓差异':'warehouse_arrival_variance',
                           '破损涨箱-报废':'swollen_boxes_scrap',
                           '破损涨箱-正常发货':'swollen_boxes_normal_shipment',
                           '外箱破损锁定':'outer_box_damage_lock',
                           '到仓备注':'warehouse_arrival_remarks',
                           '产品线匹配项目组':'product_line_matching_project_team',
                           '款型':'style',
                           '产品线等级':'product_line_level',
                           '标准预计送仓月份':'standard_estimated_warehouse_delivery_mon',
                           '公司主体':'corporate_entity',
                           '产品线':'product_line',
                           '仓库':'warehouse',
                           '实际上架':'actual_shelving2',
                           '标准预计送仓':'standard_estimated_warehouse_delivery2'
                           
    }, inplace=True)
    data_o.columns = [c.replace(' ','_').replace('(','_').replace(')', '').lower() for c in data_o.columns]
    data_o['snapshot'] = (today - timedelta(days=1)).strftime('%Y-%m-%d')
    data=data_o
    return data


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

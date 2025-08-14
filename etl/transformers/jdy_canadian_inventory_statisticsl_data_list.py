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
    #date_end = kwargs['execution_date'].strftime('%Y-%m-%d')
    today = datetime.now()
    date_seven_days_ago = today - timedelta(days=0)
    date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    date_end = date_seven_days_ago.strftime('%Y-%m-%d')
    app_id, entry_id = data.iloc[0]['app_id'], data.iloc[0]['entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)
    if data_o is None:
        return {}
    data_o.rename(columns=widgets_name, inplace=True)
    data_o.rename(columns={'序号':'serial_number',
                           '产品名称':'product name',
                           '产品线':'Product Line',
                           '款型':'style',
                           '单价':'price',
                           '蒙特利尔仓可售库存':'Montreal warehouse available inventory for sale',
                           '蒙特利尔仓未上架':'Montreal warehouse not listed yet',
                           '蒙特利尔仓二程调拨库存':'Montreal warehouse secondary transfer inventory',
                           '海运在途库存':'Inventory in transit by sea freight',
                           'ATC-YVR1可售库存':'ATC YVR1 available inventory',
                           'ATC-YVR1仓仓未上架':'ATC YVR1 warehouse not listed',
                           'ATC-YVR1二程调拨库存':'ATC YVR1 secondary transfer inventory',
                           '总可售库存':'Total sellable inventory',
                           '总库存数量（在仓+在途）':'Total Inventory Quantity In Stock In Transit',
                           '总库存金额（在仓+在途）':'Total Inventory Value In Stock In Transit',
                           '数据时间':'data_time'
                           }, inplace=True)
    data_o.columns = [c.replace(' ','_').replace('(','_').replace(')', '').lower() for c in data_o.columns]
    data_o['snapshot'] = (today - timedelta(days=3)).strftime('%Y-%m-%d')
    if 'createtime' in data_o.columns:
        # 将 createTime 转换为 datetime 类型（假设原始是 UTC 时间）
        data_o['createtime'] = pd.to_datetime(data_o['createtime'], errors='coerce', utc=True)
        # 转换为中国时间 (Asia/Shanghai, UTC+8)
        data_o['createtime_cn'] = data_o['createtime'].dt.tz_convert('Asia/Shanghai')

        # 筛选下午 4 点 (16:00) 以后的数据
        afternoon_threshold = pd.Timestamp.now(tz='Asia/Shanghai').replace(hour=12, minute=0, second=0,
                                                                           microsecond=0).time()
        data_o = data_o[data_o['createtime_cn'].dt.time > afternoon_threshold]

        # 日志输出筛选结果
        if not data_o.empty:
            kwarg_logger.info(f"下午 4 点以后的记录数量: {len(data_o)}")
            kwarg_logger.info(
                f"下午 4 点以后的记录示例:\n{data_o[['createtime', 'createtime_cn']].head().to_dict('records')}")
        else:
            kwarg_logger.warning("没有找到下午 4 点以后的数据")

        # 删除临时列（可选）
        data_o = data_o.drop(columns=['createtime_cn'])
    else:
        kwarg_logger.warning("数据中不存在 createtime 列，无法筛选下午 4 点以后的数据")
    return data_o


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

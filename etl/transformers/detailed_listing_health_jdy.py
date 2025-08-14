from etl.utils.jdy_api_wrapper import load_entry_datalist
import pandas as pd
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
    app_id, entry_id = data.loc['Detailed Listing Health', 'app_id'], data.loc['Detailed Listing Health', 'entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)#, run_limit=3)

    data_o.rename(columns=widgets_name, inplace=True)
    data_o.rename(columns={'更新日期':'update','Impression Percentile (by Class)':'impression_percentile','Impression Rank (by Class)':'impression_rank'}, inplace=True)
    for c in ['createTime', 'updateTime', 'deleteTime']:
        data_o[c] = pd.to_datetime(data_o[c])
    data_o.columns = [c.replace(' ','_').lower() for c in data_o.columns]
    return data_o


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

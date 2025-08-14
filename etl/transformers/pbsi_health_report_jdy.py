from etl.utils.jdy_api_wrapper import load_entry_datalist
import pandas as pd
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

    widgets_name = data_2[['widgetName', 'label']].set_index('widgetName').to_dict()['label']
    kwarg_logger = kwargs.get('logger')
    date_end = kwargs['execution_date'].strftime('%Y-%m-%d')
    date_start = '2024-01-01'
    data = data.set_index('name')
    app_id, entry_id = data.loc['PBSI Health Report', 'app_id'], data.loc['PBSI Health Report', 'entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)#, run_limit=3)

    data_o.rename(columns=widgets_name, inplace=True)
    data_o.rename(columns={'更新日期':'update',
    'Is SRB?':'is srb',
    'Is SKU Wayfair Verified? (Y/N)':'Is SKU Wayfair Verified',
    'Is SKU Violating? (Y/N)':'Is SKU Violating',
    'Months in Violation (Overall)':'Months in Violation_Overall',
    'SKU requires exclusivity? (Y/N)':'SKU requires exclusivity',
    'SKU Violating Exclusivity? (Y/N)':'SKU Violating Exclusivity',
    'Months in Violation (Exclusivity)':'Months in Violation_Exclusivity',
    'Part has an exclusivity violation? (Y/N)':'Part has an exclusivity violation',
    'SKU Violating Pricing? (Y/N)':'SKU Violating Pricing',
    'Months in Violation (Pricing)':'Months in Violation_Pricing',
    'SKU Violating Value Score? (Y/N)':'SKU Violating Value Score',
    'Months in Violation (Value Score)':'Months in Violation Value Score',
    'Part has a pricing recommendation? (Y/N)':'Part has a pricing recommendation',
    'SKU Violating Reviews? (Y/N)':'SKU Violating Reviews',
    'Months in Violation (Reviews)':'Months in Violation Reviews',
    'SKU Violating Incidence & Returns? (Y/N)':'SKU Violating Incidence Returns',
    'Months in Violation (Incidence & Returns)':'Months in Violation Incidence Returns',
    'SKU Violating Imagery? (Y/N)':'SKU Violating Imagery',
    'Months in Violation (Imagery)':'Months in Violation Imagery',
    'Part needs Environmental Image (Y/N)':'Part needs Environmental Image',
    'Review Rating - Class Threshold L6M':'Review Rating Class Threshold L6M',
    'Buyer\'s Remorse Return Rate L6M':'Buyer Remorse Return Rate L6M',
    'Blended Incidence and Return Rate - Class Threshold L6M':'Blended Incidence and Return Rate Class Threshold L6M'
    }, inplace=True)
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

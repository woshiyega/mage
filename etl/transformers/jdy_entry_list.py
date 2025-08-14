import pandas as pd
import requests
from etl.utils.jdy_api_wrapper import load_entry_list
if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@transformer
def transform(data, *args, **kwargs):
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
    results = []
    for idx, row in data.iterrows():
        entry = load_entry_list(app_id=row['app_id'] , bearer=kwargs['bearer'], kwarg_logger=kwarg_logger)
        if entry is not None:
            entry['app_name'] = row['name']
            results.append(entry)
    data = pd.concat(results, axis=0)
    return data


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

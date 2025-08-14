if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

import numpy as np
import pandas as pd

@transformer
def transform(data, data_1, *args, **kwargs):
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
    df_valid_series = data[0]
    df_valid_sessions = data_1[0]

    left_cols = ['sale_platform', 'products_id', 'purchase_date_pst']
    right_cols = ['sale_platform', 'products_id', 'record_date']
    df_data_merge = pd.merge(df_valid_series, df_valid_sessions, left_on=left_cols, right_on=right_cols, how='left')
    df_data_merge = df_data_merge.drop(columns=['record_date'])

    return df_data_merge


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

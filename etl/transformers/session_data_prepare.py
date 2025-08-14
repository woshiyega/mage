if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

import pandas as pd
import numpy as np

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
    df_sessions_data = data.copy()
    print('df_sessions_data: ', df_sessions_data.shape)
    print('df_sessions_data: ', df_sessions_data.head())

    df_sessions_data['sales_channel'] = 'ALL'
    df_sessions_data['sale_platform'] = 'ALL'
    df_sessions_data['record_date'] = df_sessions_data.apply(lambda r: str(r['record_date'])[0:10], axis=1)

    #df_sessions_data_all = pd.concat([data, df_sessions_data], axis=0)
    group_cols = ['sale_platform', 'products_id', 'record_date']
    df_valid_sessions = df_sessions_data.groupby(group_cols)['sessions', 'page_views'].agg([np.sum]).reset_index()
    df_valid_sessions.columns = group_cols + ['sessions', 'page_views']
    
    #df_valid_sessions_filter = df_valid_sessions.loc[df_valid_sessions['products_id'].str.startswith('P'), ]
    df_valid_sessions_filter = df_valid_sessions
    print('df_valid_sessions_filter: ', df_valid_sessions_filter.shape)
    print('df_valid_sessions_filter: ', df_valid_sessions_filter.head())

    return (df_valid_sessions_filter, df_sessions_data)


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

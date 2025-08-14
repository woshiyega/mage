if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

import numpy as np
import pandas as pd 

def calc_days_len(series):
    dt = pd.to_datetime(series)
    return (dt.max() - dt.min()).days + 1

## 促销日期
promotion_date_list = ['2022-07-12','2022-07-13','2022-11-25','2022-11-26','2022-11-27','2022-11-28','2022-10-11','2022-10-12',
                       '2023-07-11','2023-07-12','2023-11-24','2023-11-25','2023-11-26','2023-11-27','2023-10-10','2023-10-11',
                       '2024-07-16','2024-07-17',
                       '2024-11-21','2024-11-22','2024-11-23','2024-11-24','2024-11-25','2024-11-26','2024-11-27','2024-11-28','2024-11-29',
                       '2024-12-02','2024-10-10','2024-10-11',
                       '2025-07-15','2025-07-16','2025-11-28','2025-12-01','2025-10-10','2025-10-11',
                      ]
def get_promotion_date(start_date, end_date, date_list):
    result = False, None
    for dt in date_list:
        if (dt >= start_date) and (dt <= end_date):
            result = True, dt
            break
    return result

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
    df_valid_series = data
    print('df_valid_series, sale_platform: ', df_valid_series['sale_platform'].unique())
    # SHEIN
    # WAYFAIR
    # TEMU
    # TIKTOK
    # 独立站
    # AMAZON
    # WALMART
    # ALL
    # 选择样本
    df_valid_series_sample = df_valid_series.loc[df_valid_series['sale_platform'].isin(['ALL']), ]
    print('df_valid_series_sample: ', df_valid_series_sample.shape)
    print('df_valid_series_sample: \n', df_valid_series_sample.head())
    print('df_valid_series_sample: \n', df_valid_series_sample.dtypes)

    group_cols = ['sale_platform', 'products_id']
    df_valid_series_sample['seq_len'] = df_valid_series_sample.groupby(group_cols)['purchase_date_pst'].transform('count')
    df_valid_series_sample['days_len'] = df_valid_series_sample.groupby(group_cols)['purchase_date_pst'].transform(calc_days_len)
    df_valid_series_sample['flag_promotion_day'] = df_valid_series_sample.apply(lambda r: get_promotion_date(r['purchase_date_pst'], r['purchase_date_pst'], promotion_date_list)[0], axis=1)

    df_valid_series_sample_filter = df_valid_series_sample.loc[df_valid_series_sample['products_id'].str.startswith('P'), ]
    print('df_valid_series_sample_filter: ', df_valid_series_sample_filter.shape)
    print('df_valid_series_sample_filter: \n', df_valid_series_sample_filter.head())

    return (df_valid_series_sample, df_valid_series_sample_filter)


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

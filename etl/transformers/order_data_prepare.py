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
    df_order_data = data.copy()
    print('df_order_data: ', df_order_data.shape)

    df_order_data['sales_channel'] = 'ALL'
    df_order_data['sale_platform'] = 'ALL'
    #df_order_data_all = pd.concat([data, df_order_data], axis=0)
    df_order_data_all = df_order_data

    print('df_order_data_all: ', df_order_data_all.shape)
    print('df_order_data_all: \n', df_order_data_all.head())

    print('df_order_data_all: ', df_order_data_all.shape)
    df_order_data_all_filter = df_order_data_all.loc[df_order_data_all['platform_status']!='已取消', ]
    print('df_order_data_all platform_status filter: ', df_order_data_all_filter.shape)
    #df_order_data_all_filter = df_order_data_all.loc[df_order_data_all['products_id'].str.startswith('P'), ]
    print('df_order_data_all products_id filter: ', df_order_data_all_filter.shape)
    print('df_order_data_all products_id filter: ', df_order_data_all_filter.head())
    df_order_data_all_filter['shipping_price_discount'] = df_order_data_all_filter['shipping_price_platform_discount'] + df_order_data_all_filter['shipping_price_seller_discount']
    df_order_data_all_filter['purchase_date_pst'] = df_order_data_all_filter.apply(lambda r: str(r['purchase_date_pst'])[0:10], axis=1)

    #group_columns = ['sale_platform', 'msku', 'products_id', 'purchase_date_pst','first_level_category_name', 'secondary_category_name', 'seasonal']
    group_cols = ['sale_platform', 'products_id', 'purchase_date_pst','first_level_category_name', 'secondary_category_name', 'seasonal']
    df_valid_series = df_order_data_all_filter.groupby(group_cols)['quantity_ordered','item_price', 'net_sale', 'promotion_discount','refund','shipping_price_discount'].agg([np.sum]).reset_index()
    df_valid_series.columns = group_cols + ['quantity_ordered','item_price', 'net_sale', 'promotion_discount','refund','shipping_price_discount']
    
    df_valid_series['item_price_unit'] = df_valid_series['item_price'].astype(float)/df_valid_series['quantity_ordered']
    df_valid_series['net_sale_price_unit'] = df_valid_series['net_sale'].astype(float)/df_valid_series['quantity_ordered']
    
    print('df_valid_series: ', df_valid_series.shape)
    print('df_valid_series: \n', df_valid_series.head())

    return (df_valid_series, df_order_data_all)


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    x = df_order_data_all.loc[df_order_data_all['sale_platform']=='ALL', ].shape[0]
    y = df_order_data_all.loc[df_order_data_all['sale_platform']!='ALL', ].shape[0]

    assert output is not None, 'The output is undefined'
    assert x==y, 'The output number of records is not equal'
    

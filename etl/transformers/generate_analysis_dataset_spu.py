import pandas as pd
import numpy as np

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
    print('input shape: ', data[0].shape)
    df_amazon_final_filter_t = data[0]
    
    groupby_cols = ['SPU', 'lifecycle_type', 'add_date_spu', 'diff_weeks_spu']
    df_amazon_final_filter_analysis_week_start_end_spu = df_amazon_final_filter_t.groupby(groupby_cols)['purchase_date_pst'].agg([np.min, np.max]).reset_index()
    df_amazon_final_filter_analysis_week_start_end_spu = df_amazon_final_filter_analysis_week_start_end_spu.rename(columns={'min':'start_date', 'max':'end_date'})
    df_amazon_final_filter_analysis_week_start_end_spu['start_date'] = df_amazon_final_filter_analysis_week_start_end_spu.apply(lambda r: str(r['start_date'])[0:10], axis=1)
    df_amazon_final_filter_analysis_week_start_end_spu['end_date'] = df_amazon_final_filter_analysis_week_start_end_spu.apply(lambda r: str(r['end_date'])[0:10], axis=1)
    print('df_amazon_final_filter_analysis_week_start_end_spu: ', df_amazon_final_filter_analysis_week_start_end_spu.shape)
    print('df_amazon_final_filter_analysis_week_start_end_spu:\n ', df_amazon_final_filter_analysis_week_start_end_spu.head())
    
    groupby_cols = ['SPU', 'lifecycle_type', 'add_date_spu', 'diff_weeks_spu']
    df_amazon_final_filter_analysis_quantity_spu = df_amazon_final_filter_t.groupby(groupby_cols)['quantity_ordered','item_price'].agg([np.sum]).reset_index()
    df_amazon_final_filter_analysis_quantity_spu.columns = groupby_cols + ['quantity','item_price']
    df_amazon_final_filter_analysis_quantity_spu['item_price'] = df_amazon_final_filter_analysis_quantity_spu['item_price'].astype(float)/df_amazon_final_filter_analysis_quantity_spu['quantity'].astype(float)
    print('df_amazon_final_filter_analysis_quantity_spu: ', df_amazon_final_filter_analysis_quantity_spu.shape)
    print('df_amazon_final_filter_analysis_quantity_spu:\n ', df_amazon_final_filter_analysis_quantity_spu.head())

    groupby_cols = ['SPU', 'lifecycle_type', 'add_date_spu', 'diff_weeks_spu']
    df_amazon_final_filter_analysis_spu_other = df_amazon_final_filter_t.groupby(groupby_cols)['item_price','sessions','inventory_quantity_oversea_platform','average_star','aCoAS','cost', 'clicks','impressions', 'sales', 'conversions', 'item_sales', 'total_sales', 'aCoS', 'aSoAS', 'ROAS'].agg([np.mean]).reset_index()
    df_amazon_final_filter_analysis_spu_other.columns = groupby_cols + ['item_price','sessions','inventory_quantity_oversea_platform','average_star','aCoAS','cost', 'clicks','impressions', 'sales', 'conversions', 'item_sales', 'total_sales', 'aCoS', 'aSoAS', 'ROAS']
    print('df_amazon_final_filter_analysis_spu_other: ', df_amazon_final_filter_analysis_spu_other.shape)
    print('df_amazon_final_filter_analysis_spu_other: \n', df_amazon_final_filter_analysis_spu_other.head())

    groupby_cols = ['SPU', 'lifecycle_type', 'add_date_spu', 'diff_weeks_spu']
    df_amazon_final_filter_t_spu_group_cnt = df_amazon_final_filter_t.groupby(groupby_cols)['item_price'].agg([len]).reset_index()
    print('df_amazon_final_filter_t_spu_group_cnt: ', df_amazon_final_filter_t_spu_group_cnt.shape)
    print('df_amazon_final_filter_t_spu_group_cnt:\n ', df_amazon_final_filter_t_spu_group_cnt.head())

    df_amazon_final_filter_analysis_spu_other_t = pd.merge(df_amazon_final_filter_analysis_spu_other, df_amazon_final_filter_t_spu_group_cnt, on=groupby_cols, how='left')
    print('df_amazon_final_filter_analysis_spu_other_t: ', df_amazon_final_filter_analysis_spu_other_t.shape)
    print('df_amazon_final_filter_analysis_spu_other_t:\n ', df_amazon_final_filter_analysis_spu_other_t.head())

    df_amazon_final_filter_analysis_spu = pd.merge(df_amazon_final_filter_analysis_week_start_end_spu, 
                                           df_amazon_final_filter_analysis_quantity_spu, on=groupby_cols,how='left')
    df_amazon_final_filter_analysis_spu = pd.merge(df_amazon_final_filter_analysis_spu, 
                                            df_amazon_final_filter_analysis_spu_other_t[['SPU', 'lifecycle_type', 'add_date_spu', 'diff_weeks_spu', 
        'sessions', 'inventory_quantity_oversea_platform', 'average_star', 'aCoAS', 'cost',
        'clicks', 'impressions', 'sales', 'conversions', 'item_sales',
        'total_sales', 'aCoS', 'aSoAS', 'ROAS', 'len']], on=groupby_cols,how='left')
    print('df_amazon_final_filter_analysis_spu: ', df_amazon_final_filter_analysis_spu.shape)
    print('df_amazon_final_filter_analysis_spu:\n ', df_amazon_final_filter_analysis_spu.head())

    df_amazon_final_filter_analysis_spu['cvr_session'] = df_amazon_final_filter_analysis_spu['quantity'].astype(float)/df_amazon_final_filter_analysis_spu['sessions'].astype(float)
    df_amazon_final_filter_analysis_spu['CTR'] = df_amazon_final_filter_analysis_spu['clicks'].astype(float)/df_amazon_final_filter_analysis_spu['impressions'].astype(float)
    df_amazon_final_filter_analysis_spu['CPC'] = df_amazon_final_filter_analysis_spu['cost'].astype(float)/df_amazon_final_filter_analysis_spu['clicks'].astype(float)
    df_amazon_final_filter_analysis_spu['CVR'] = df_amazon_final_filter_analysis_spu['conversions'].astype(float)/df_amazon_final_filter_analysis_spu['clicks'].astype(float)
    df_amazon_final_filter_analysis_spu['CPA'] = df_amazon_final_filter_analysis_spu['cost'].astype(float)/df_amazon_final_filter_analysis_spu['conversions'].astype(float)
    
    df_spu_index_check = df_amazon_final_filter_analysis_spu.groupby(['SPU', 'lifecycle_type', 'add_date_spu', 'diff_weeks_spu', 'start_date',
       'end_date'])['quantity', 'item_price',
       'sessions', 'inventory_quantity_oversea_platform', 'average_star', 'aCoAS', 'ROAS','CTR', 'CPC', 'CVR',
       'CPA', 'cvr_session','len'].agg([np.mean]).reset_index()
    df_spu_index_check.columns = ['SPU', 'lifecycle_type', 'add_date_spu', 'diff_weeks_spu', 'start_date',
        'end_date'] + ['quantity', 'item_price',
        'sessions', 'inventory_quantity_oversea_platform', 'average_star', 'aCoAS', 'ROAS', 'CTR', 'CPC', 'CVR',
        'CPA', 'cvr_session', 'len']

    print('df_spu_index_check: ', df_spu_index_check.shape)
    print('df_spu_index_check:\n ', df_spu_index_check.head())

    df_spu_index_check['add_date_spu'] = df_spu_index_check['add_date_spu'].astype(str)

    return (df_spu_index_check, df_amazon_final_filter_analysis_spu)


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

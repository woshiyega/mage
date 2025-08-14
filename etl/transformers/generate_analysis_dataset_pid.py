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
    
    groupby_cols = ['PID', 'pid_name', 'add_date_goods', 'diff_weeks_goods']
    df_amazon_final_filter_analysis_week_start_end = df_amazon_final_filter_t.groupby(groupby_cols)['purchase_date_pst'].agg([np.min, np.max]).reset_index()
    df_amazon_final_filter_analysis_week_start_end = df_amazon_final_filter_analysis_week_start_end.rename(columns={'min':'start_date', 'max':'end_date'})
    df_amazon_final_filter_analysis_week_start_end['start_date'] = df_amazon_final_filter_analysis_week_start_end.apply(lambda r: str(r['start_date'])[0:10], axis=1)
    df_amazon_final_filter_analysis_week_start_end['end_date'] = df_amazon_final_filter_analysis_week_start_end.apply(lambda r: str(r['end_date'])[0:10], axis=1)
    print('df_amazon_final_filter_analysis_week_start_end: ', df_amazon_final_filter_analysis_week_start_end.shape)
    print('df_amazon_final_filter_analysis_week_start_end:\n ', df_amazon_final_filter_analysis_week_start_end.head())

    groupby_cols = ['PID', 'pid_name', 'add_date_goods', 'diff_weeks_goods']
    df_amazon_final_filter_analysis_quantity = df_amazon_final_filter_t.groupby(groupby_cols)['quantity_ordered','item_price'].agg([np.sum]).reset_index()
    df_amazon_final_filter_analysis_quantity.columns = groupby_cols + ['quantity','item_price']
    df_amazon_final_filter_analysis_quantity['item_price'] = df_amazon_final_filter_analysis_quantity['item_price'].astype(float)/df_amazon_final_filter_analysis_quantity['quantity'].astype(float)
    print('df_amazon_final_filter_analysis_quantity: ', df_amazon_final_filter_analysis_quantity.shape)
    print('df_amazon_final_filter_analysis_quantity:\n ', df_amazon_final_filter_analysis_quantity.head())

    groupby_cols = ['PID', 'pid_name', 'add_date_goods', 'diff_weeks_goods']
    df_amazon_final_filter_analysis_other = df_amazon_final_filter_t.groupby(groupby_cols)['item_price','sessions','inventory_quantity_oversea_platform','average_star','aCoAS','cost', 'clicks','impressions', 'sales', 'conversions', 'item_sales', 'total_sales', 'aCoS', 'aSoAS', 'ROAS'].agg([np.mean]).reset_index()
    df_amazon_final_filter_analysis_other.columns = groupby_cols + ['item_price','sessions','inventory_quantity_oversea_platform','average_star','aCoAS','cost', 'clicks','impressions', 'sales', 'conversions', 'item_sales', 'total_sales', 'aCoS', 'aSoAS', 'ROAS']
    print('df_amazon_final_filter_analysis_other: ', df_amazon_final_filter_analysis_other.shape)
    print('df_amazon_final_filter_analysis_other:\n ', df_amazon_final_filter_analysis_other.head())

    df_amazon_final_filter_t_group_cnt = df_amazon_final_filter_t.groupby(groupby_cols)['item_price'].agg([len]).reset_index()
    print('df_amazon_final_filter_t_group_cnt: ', df_amazon_final_filter_t_group_cnt.shape)
    print('df_amazon_final_filter_t_group_cnt:\n ', df_amazon_final_filter_t_group_cnt.head())

    df_amazon_final_filter_analysis_other_t = pd.merge(df_amazon_final_filter_analysis_other, df_amazon_final_filter_t_group_cnt, on=groupby_cols, how='left')
    print('df_amazon_final_filter_analysis_other_t: ', df_amazon_final_filter_analysis_other_t.shape)
    print('df_amazon_final_filter_analysis_other_t:\n ', df_amazon_final_filter_analysis_other_t.head())

    df_amazon_final_filter_analysis = pd.merge(df_amazon_final_filter_analysis_week_start_end, 
                                           df_amazon_final_filter_analysis_quantity[groupby_cols + ['quantity']], on=groupby_cols,how='left')
    df_amazon_final_filter_analysis = pd.merge(df_amazon_final_filter_analysis, 
                                            df_amazon_final_filter_analysis_other_t, on=groupby_cols,how='left')
    print('df_amazon_final_filter_analysis: ', df_amazon_final_filter_analysis.shape)
    print('df_amazon_final_filter_analysis:\n ', df_amazon_final_filter_analysis.head())

    df_spu_itemid = df_amazon_final_filter_t[['SPU','PID', 'lifecycle_type']].groupby(['SPU','PID','lifecycle_type']).value_counts().reset_index()
    print('df_spu_itemid: ', df_spu_itemid.shape)
    print('df_spu_itemid:\n ', df_spu_itemid.head())

    df_amazon_final_filter_analysis_t = pd.merge(df_amazon_final_filter_analysis, df_spu_itemid[['SPU','PID','lifecycle_type']], on='PID', how='left')
    print('df_amazon_final_filter_analysis_t: ', df_amazon_final_filter_analysis_t.shape)
    print('df_amazon_final_filter_analysis_t:\n ', df_amazon_final_filter_analysis_t.head())

    df_amazon_final_filter_analysis_t['cvr_session'] = df_amazon_final_filter_analysis_t['quantity'].astype(float)/df_amazon_final_filter_analysis_t['sessions'].astype(float)
    df_amazon_final_filter_analysis_t['CTR'] = df_amazon_final_filter_analysis_t['clicks'].astype(float)/df_amazon_final_filter_analysis_t['impressions'].astype(float)
    df_amazon_final_filter_analysis_t['CPC'] = df_amazon_final_filter_analysis_t['cost'].astype(float)/df_amazon_final_filter_analysis_t['clicks'].astype(float)
    df_amazon_final_filter_analysis_t['CVR'] = df_amazon_final_filter_analysis_t['conversions'].astype(float)/df_amazon_final_filter_analysis_t['clicks'].astype(float)
    df_amazon_final_filter_analysis_t['CPA'] = df_amazon_final_filter_analysis_t['cost'].astype(float)/df_amazon_final_filter_analysis_t['conversions'].astype(float)
    
    df_amazon_final_filter_analysis = df_amazon_final_filter_analysis_t[['SPU', 'PID', 'pid_name', 'add_date_goods', 'diff_weeks_goods', 'start_date',
        'end_date', 'lifecycle_type', 'quantity', 'item_price', 'sessions', 'inventory_quantity_oversea_platform',
        'average_star', 'aCoAS','CTR', 'CPC', 'CVR','CPA','cvr_session', 'cost', 'clicks', 'impressions', 'sales',
        'conversions', 'item_sales', 'total_sales', 'aCoS', 'aSoAS', 'ROAS',
        'len']]
    print('df_amazon_final_filter_analysis: ', df_amazon_final_filter_analysis.shape)
    print('df_amazon_final_filter_analysis:\n ', df_amazon_final_filter_analysis.head())

    df_itemid_index_check = df_amazon_final_filter_analysis.groupby(['SPU','PID', 'pid_name','lifecycle_type','add_date_goods','diff_weeks_goods','start_date',
       'end_date'])['quantity', 'item_price',
       'sessions', 'inventory_quantity_oversea_platform', 'average_star', 'aCoAS', 'ROAS','CTR', 'CPC', 'CVR',
       'CPA', 'cvr_session', 'len'].agg([np.mean]).reset_index()
    df_itemid_index_check.columns = ['SPU','PID', 'pid_name','lifecycle_type', 'add_date_goods', 'diff_weeks_goods','start_date',
       'end_date'] + ['quantity', 'item_price',
        'sessions', 'inventory_quantity_oversea_platform', 'average_star', 'aCoAS', 'ROAS', 'CTR', 'CPC', 'CVR',
        'CPA', 'cvr_session', 'len']

    print('df_itemid_index_check: ', df_itemid_index_check.shape)
    print('df_itemid_index_check:\n ', df_itemid_index_check.head())

    df_itemid_index_check['add_date_goods'] = df_itemid_index_check['add_date_goods'].astype(str)

    return (df_itemid_index_check, df_amazon_final_filter_analysis)


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

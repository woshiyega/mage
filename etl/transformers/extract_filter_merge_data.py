import pandas as pd
import numpy as np

if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@transformer
def transform(data, data_2, data_3, data_4, data_5, data_6, data_7, *args, **kwargs):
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

    # 订单
    df_lc_amazon_subset = data[['sales_channel', 'sale_platform', 'shop_name', 'purchase_date_pst','order_id', 'platform_status', 'msku', 'quantity_ordered',
       'currency_code', 'item_price', 'net_sale', 'MSKU', 'SPU', 'PID', 'pid_name', 'seller_sku', 'add_date']]
    print('df_lc_amazon_subset: ', df_lc_amazon_subset.shape)
    #df_lc_amazon_subset_analysis = df_lc_amazon_subset.loc[df_lc_amazon_subset['MSKU']!='',:]
    #print(df_lc_amazon_subset_analysis.shape)

    df_lc_amazon_subset_analysis_t = df_lc_amazon_subset.loc[~df_lc_amazon_subset['seller_sku'].isna(), :]
    print('df_lc_amazon_subset_analysis_t: ', df_lc_amazon_subset_analysis_t.shape)
    df_lc_amazon_subset_analysis_t['diff_days'] = (pd.to_datetime(df_lc_amazon_subset_analysis_t['purchase_date_pst']) - pd.to_datetime(df_lc_amazon_subset_analysis_t['add_date'])).dt.days
    df_lc_amazon_subset_analysis_t['diff_weeks'] = df_lc_amazon_subset_analysis_t.apply(lambda r: int(f"{r['diff_days']//7:03}"), axis=1)

    df_spu_date = df_lc_amazon_subset_analysis_t.groupby('SPU')['add_date'].agg(min).reset_index()
    df_spu_date.rename(columns={'add_date':'add_date_spu'}, inplace=True)
    print('df_spu_date: ', df_spu_date.shape)
    print('df_spu_date: \n', df_spu_date.head())
    df_lc_amazon_subset_analysis_tt = pd.merge(df_lc_amazon_subset_analysis_t, df_spu_date, on='SPU', how='left')
    df_spu_date_purchase = df_lc_amazon_subset_analysis_t.groupby('SPU')['purchase_date_pst'].agg(min).reset_index()
    df_spu_date_purchase.rename(columns={'purchase_date_pst':'add_date_spu_purchase'}, inplace=True)
    print('df_spu_date_purchase: ', df_spu_date_purchase.shape)
    print('df_spu_date_purchase: \n', df_spu_date_purchase.head())
    df_lc_amazon_subset_analysis_tt = pd.merge(df_lc_amazon_subset_analysis_tt, df_spu_date_purchase, on='SPU', how='left')

    df_goods_date = df_lc_amazon_subset_analysis_t.groupby('PID')['add_date'].agg(min).reset_index()
    df_goods_date.rename(columns={'add_date':'add_date_goods'}, inplace=True)
    print('df_goods_date: ', df_goods_date.shape)
    print('df_goods_date: \n', df_goods_date.head())
    df_lc_amazon_subset_analysis_tt = pd.merge(df_lc_amazon_subset_analysis_tt, df_goods_date, on='PID', how='left')

    df_lc_amazon_subset_analysis_tt['diff_days_spu'] = (pd.to_datetime(df_lc_amazon_subset_analysis_tt['purchase_date_pst']) - pd.to_datetime(df_lc_amazon_subset_analysis_tt['add_date_spu'])).dt.days
    df_lc_amazon_subset_analysis_tt['diff_weeks_spu'] = df_lc_amazon_subset_analysis_tt.apply(lambda r: int(f"{r['diff_days_spu']//7:03}"), axis=1)
    df_lc_amazon_subset_analysis_tt['diff_month_spu'] = df_lc_amazon_subset_analysis_tt.apply(lambda r: int(f"{r['diff_days_spu']//30:03}"), axis=1)
    df_lc_amazon_subset_analysis_tt['diff_days_spu_purchase'] = (pd.to_datetime(df_lc_amazon_subset_analysis_tt['purchase_date_pst']) - pd.to_datetime(df_lc_amazon_subset_analysis_tt['add_date_spu_purchase'])).dt.days
    df_lc_amazon_subset_analysis_tt['diff_weeks_spu_purchase'] = df_lc_amazon_subset_analysis_tt.apply(lambda r: int(f"{r['diff_days_spu_purchase']//7:03}"), axis=1)
    df_lc_amazon_subset_analysis_tt['diff_month_spu_purchase'] = df_lc_amazon_subset_analysis_tt.apply(lambda r: int(f"{r['diff_days_spu_purchase']//30:03}"), axis=1)
    df_lc_amazon_subset_analysis_tt['diff_days_goods'] = (pd.to_datetime(df_lc_amazon_subset_analysis_tt['purchase_date_pst']) - pd.to_datetime(df_lc_amazon_subset_analysis_tt['add_date_goods'])).dt.days
    df_lc_amazon_subset_analysis_tt['diff_weeks_goods'] = df_lc_amazon_subset_analysis_tt.apply(lambda r: int(f"{r['diff_days_goods']//7:03}"), axis=1)
    df_lc_amazon_subset_analysis_tt['diff_month_goods'] = df_lc_amazon_subset_analysis_tt.apply(lambda r: int(f"{r['diff_days_goods']//30:03}"), axis=1)

    print('df_lc_amazon_subset_analysis_tt: ', df_lc_amazon_subset_analysis_tt.shape)
    print('df_lc_amazon_subset_analysis_tt: \n', df_lc_amazon_subset_analysis_tt.head())

    df_amazon_add_date_filter = df_lc_amazon_subset_analysis_tt.loc[df_lc_amazon_subset_analysis_tt['add_date'].astype(str)>='2022-01-01',:]
    df_amazon_final_filter = df_amazon_add_date_filter.loc[df_amazon_add_date_filter['SPU']!='',:]
    print('df_amazon_add_date_filter: ', df_amazon_final_filter.shape)
    df_amazon_final_filter = df_amazon_final_filter.loc[df_amazon_final_filter['platform_status'] != '已取消',:]
    print('df_amazon_final_filter: ', df_amazon_final_filter.shape)
    print('df_amazon_final_filter: \n', df_amazon_final_filter.head())
    

    # 流量
    df_stats_traffic_amazon = data_2
    print('df_stats_traffic_amazon: ', df_stats_traffic_amazon.shape)
    print('df_stats_traffic_amazon: \n', df_stats_traffic_amazon.head())

    # 库存
    df_vw_storage_report_sku_spu = data_3
    df_vw_storage_report_sku_spu['SPU'] = df_vw_storage_report_sku_spu.apply(lambda r: r['SPU'].strip() if r['SPU']!= None else r['SPU'], axis=1)
    df_vw_storage_report_sku_spu['snapshot_dt'] = df_vw_storage_report_sku_spu.apply(lambda r: str(r['snapshot_dt']).strip()[:10], axis=1)
    print('df_vw_storage_report_sku_spu: ', df_vw_storage_report_sku_spu.shape)
    print('df_vw_storage_report_sku_spu: \n', df_vw_storage_report_sku_spu.head())
    # sku mapping
    df_sku2productid = data_4
    print('df_sku2productid: ', df_sku2productid.shape)
    print('df_sku2productid: \n', df_sku2productid.head())
    # sku映射到pid
    #df_vw_storage_report_sku_spu_t = df_vw_storage_report_sku_spu[['SKU', 'snapshot_dt', 'SPU', '海外仓及平台仓在仓数量_sum']].rename(columns={'SPU':'SPU_s'})
    df_storage_sku2itemid = pd.merge(df_vw_storage_report_sku_spu, df_sku2productid, left_on='SKU', right_on='sku', how='left')
    print('df_storage_sku2itemid: ', df_storage_sku2itemid.shape)
    print('df_storage_sku2itemid: \n', df_storage_sku2itemid.head())
    # 用于关联订单表
    df_storage_sku2itemid_group = df_storage_sku2itemid.groupby(['snapshot_dt','item_id'])['海外仓及平台仓在仓数量_sum'].sum().reset_index()
    df_storage_sku2itemid_group = df_storage_sku2itemid_group.rename(columns={'海外仓及平台仓在仓数量_sum':'inventory_quantity_oversea_platform'})
    print('df_storage_sku2itemid_group: ', df_storage_sku2itemid_group.shape)
    print('df_storage_sku2itemid_group: \n', df_storage_sku2itemid_group.head())

    # 评论
    df_reviews_amazon = data_5
    print('df_reviews_amazon: ', df_reviews_amazon.shape)
    print('df_reviews_amazon: \n', df_reviews_amazon.head())

    # 广告
    df_ads_product = data_6
    print('df_ads_product: ', df_ads_product.shape)
    print('df_ads_product: \n', df_ads_product.head())

    # 人工（财务）打标
    df_lc_spu_label = data_7
    print('df_lc_spu_label: ', df_lc_spu_label.shape)
    print('df_lc_spu_label: \n', df_lc_spu_label.head())

    # 关联合并
    # lefjoin 关联：
    # 主表：df_amazon_final_filter，
    # 财务打标：df_lc_spu_label，
    # 流量：df_stats_traffic_sales_msku_spu_lifecycle_amazon，
    # 评论：df_reviews_amazon
    # 广告：df_ads_product
    # 库存：df_storage_sku2itemid_group
    df_lc_spu_label_t = df_lc_spu_label[['lifecycle_type','SPU','dt_label']]
    df_amazon_final_filter_t = pd.merge(df_amazon_final_filter, df_lc_spu_label_t, left_on='SPU', right_on='SPU', how='left')
    df_amazon_final_filter_t['dt_label'] = df_amazon_final_filter_t.apply(lambda r: str(r['dt_label'])[:10], axis=1)
    print('df_amazon_final_filter_t: ', df_amazon_final_filter_t.shape)
    print('df_amazon_final_filter_t:\n', df_amazon_final_filter_t.head(1))

    df_stats_traffic_amazon['record_date'] = df_stats_traffic_amazon.apply(lambda r: str(r['record_date'])[:10], axis=1)
    df_stats_traffic_amazon_t = df_stats_traffic_amazon[['record_date','shop_id','shop_name','msku', 'sessions']]
    df_amazon_final_filter_t = pd.merge(df_amazon_final_filter_t, df_stats_traffic_amazon_t, left_on=['purchase_date_pst','shop_name','msku'], right_on=['record_date','shop_name','msku'], how='left')
    print('df_amazon_final_filter_t: ', df_amazon_final_filter_t.shape)
    print('df_amazon_final_filter_t: \n', df_amazon_final_filter_t.head(1))

    df_reviews_amazon['record_date'] = df_reviews_amazon.apply(lambda r: str(r['record_date'])[:10], axis=1)
    df_reviews_amazon_t = df_reviews_amazon[['record_date','MSKU', 'shop_name', 'average_star']].rename(columns={'record_date':'record_date_review', 'MSKU':'MSKU_review'})
    df_amazon_final_filter_t = pd.merge(df_amazon_final_filter_t, df_reviews_amazon_t, left_on=['purchase_date_pst','shop_name','msku'], right_on=['record_date_review','shop_name','MSKU_review'], how='left')
    print('df_amazon_final_filter_t: ', df_amazon_final_filter_t.shape)
    print('df_amazon_final_filter_t:\n ', df_amazon_final_filter_t.head(1))

    df_ads_product_t1 = df_ads_product.groupby(['create_date', 'MSKU_ad', 'shop_name'])['cost', 'clicks','impressions','sales','conversions','item_sales','total_sales'].agg([np.sum]).reset_index()
    df_ads_product_t1.columns = ['create_date', 'MSKU_ad', 'shop_name'] + ['cost', 'clicks','impressions','sales','conversions','item_sales','total_sales']
    print('df_ads_product_t1: ', df_ads_product_t1.shape)
    print('df_ads_product_t1:\n ', df_ads_product_t1.head(1))
    df_ads_product_t2 = df_ads_product.groupby(['create_date', 'MSKU_ad', 'shop_name'])['aCoAS', 'aCoS', 'aSoAS','ROAS'].agg([np.mean]).reset_index()
    df_ads_product_t2.columns = ['create_date', 'MSKU_ad', 'shop_name'] + ['aCoAS', 'aCoS', 'aSoAS','ROAS']
    print('df_ads_product_t2: ', df_ads_product_t2.shape)
    print('df_ads_product_t2:\n ', df_ads_product_t2.head(1))
    df_ads_product_tt = pd.merge(df_ads_product_t1, df_ads_product_t2, on= ['create_date', 'MSKU_ad', 'shop_name'], how='left')
    print('df_ads_product_tt: ', df_ads_product_tt.shape)
    print('df_ads_product_tt:\n ', df_ads_product_tt.head(1))
    df_amazon_final_filter_t = pd.merge(df_amazon_final_filter_t, df_ads_product_tt, left_on=['purchase_date_pst','shop_name','msku'], right_on=['create_date','shop_name','MSKU_ad'], how='left')
    print('df_amazon_final_filter_t: ', df_amazon_final_filter_t.shape)
    print('df_amazon_final_filter_t:\n ', df_amazon_final_filter_t.head(1))

    df_amazon_final_filter_t = pd.merge(df_amazon_final_filter_t, df_storage_sku2itemid_group, left_on=['purchase_date_pst','PID'], right_on=['snapshot_dt','item_id'], how='left')
    print('df_amazon_final_filter_t: ', df_amazon_final_filter_t.shape)
    print('df_amazon_final_filter_t:\n ', df_amazon_final_filter_t.head(1))

    df_amazon_final_filter_t['purchase_date_pst'] = df_amazon_final_filter_t['purchase_date_pst'].astype(str)
    df_amazon_final_filter_t['add_date'] = df_amazon_final_filter_t['add_date'].astype(str)
    df_amazon_final_filter_t['add_date_spu'] = df_amazon_final_filter_t['add_date_spu'].astype(str)
    df_amazon_final_filter_t['add_date_goods'] = df_amazon_final_filter_t['add_date_goods'].astype(str)
    df_amazon_final_filter_t['add_date_spu_purchase'] = df_amazon_final_filter_t['add_date_spu_purchase'].astype(str)

    # 避免groupby的key为none
    df_amazon_final_filter_t['lifecycle_type'] = df_amazon_final_filter_t['lifecycle_type'].apply(lambda x: '' if pd.isna(x) else x)

    df_amazon_final_filter_t_only_pid = df_amazon_final_filter_t.loc[df_amazon_final_filter_t['PID'].str.startswith('P'), ]
    print('df_amazon_final_filter_t_only_pid: ', df_amazon_final_filter_t_only_pid.shape)
    print('df_amazon_final_filter_t_only_pid:\n ', df_amazon_final_filter_t_only_pid.head())

    return (df_amazon_final_filter_t_only_pid, df_amazon_final_filter_t)


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    #795705
    # for check, around 795252
    #df_amazon_final_filter_t = output[1]
    #df_tmp = df_amazon_final_filter_t.loc[df_amazon_final_filter_t['purchase_date_pst'].astype(str) < '2024-12-01', ]
    #print('check output size: df_amazon_final_filter_t, before 2024-12-01: ', df_tmp.shape)

    assert output is not None, 'The output is undefined'
    #assert df_tmp.shape[1] == 795252, 'The size of the output df_amazon_final_filter_t before 2024-12-01 is exceptional'

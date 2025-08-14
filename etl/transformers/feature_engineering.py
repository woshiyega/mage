if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

import numpy as np
import pandas as pd

def my_shift(df, x, n):
    for i in range(1, n+1):
        col = x + "_lag_" + str(i)
        df[col] = df[x].shift(i)
    return df

def series_align(df_data, platform_id='sale_platform', serie_id='products_id', dt_key='purchase_date_pst'):
    df_all_list = []
    for plat in df_data[platform_id].unique():
        for id in df_data.loc[df_data[platform_id] == plat, serie_id].unique():
            df = df_data.loc[(df_data[platform_id] == plat) & (df_data[serie_id] == id), ]
            # 创建日期范围，假设您想对齐从最早销售日期到最新销售日期
            start_date = df[dt_key].min()
            end_date = df[dt_key].max()
            
            # 生成日期范围
            date_range = pd.date_range(start=start_date, end=end_date, freq='D')
            
            # 创建包含所有商品ID和日期组合的 DataFrame
            product_ids = df[serie_id].unique()
            full_index = pd.MultiIndex.from_product([product_ids, date_range], names=[serie_id, dt_key])
            
            # 合并原始数据与完整的日期范围
            df_full = pd.DataFrame(index=full_index).reset_index()
            df_full[dt_key] = df_full[dt_key].apply(lambda x: str(x)[0:10])
            
            # 合并销量数据，使用 left join
            df_merged = pd.merge(df_full, df, on=[serie_id, dt_key], how='left')
            df_merged[platform_id] = plat
            
            # 查看结果
            df_all_list.append(df_merged)
        
    df_all = pd.concat(df_all_list, axis=0)
    
    return df_all

# 按商品分组计算特征
def generate_one_feature(group):
    target = 'quantity_ordered'
    price = 'item_price'

    # 时间特征
    group['day_of_week'] = group['date'].dt.dayofweek
    group['month'] = group['date'].dt.month
    group['is_weekend'] = group['day_of_week'].isin([5,6]).astype(int)
    
    # 周期编码
    group['day_of_week_sin'] = np.sin(2 * np.pi * group['day_of_week'] / 7)
    group['day_of_week_cos'] = np.cos(2 * np.pi * group['day_of_week'] / 7)
    
    # 历史统计特征
    windows = [3,7,14,21,30,45,60]
    for w in windows:
        # historical quantity
        group[f'{target}_rolling_{w}d_mean'] = group[target].rolling(w, closed='left').mean()
        group[f'{target}_rolling_{w}d_std'] = group[target].rolling(w, closed='left').std()
        group[f'{target}_rolling_{w}d_sum'] = group[target].rolling(w, closed='left').sum()

        # historical price
        group[f'{price}_rolling_{w}d_mean'] = group[price].rolling(w, closed='left').mean()
        group[f'{price}_rolling_{w}d_std'] = group[price].rolling(w, closed='left').std()
        group[f'{price}_rolling_{w}d_sum'] = group[price].rolling(w, closed='left').sum()
    
    group[f'{target}_rolling_3-7d_mean'] = (group[f'{target}_rolling_7d_sum'] - group[f'{target}_rolling_3d_sum'])/4
    group[f'{target}_rolling_7-14d_mean'] = (group[f'{target}_rolling_14d_sum'] - group[f'{target}_rolling_7d_sum'])/4
    group[f'{target}_rolling_14-21d_mean'] = (group[f'{target}_rolling_21d_sum'] - group[f'{target}_rolling_14d_sum'])/7
    group[f'{target}_rolling_21-30d_mean'] = (group[f'{target}_rolling_30d_sum'] - group[f'{target}_rolling_21d_sum'])/9
    group[f'{target}_rolling_30-45d_mean'] = (group[f'{target}_rolling_45d_sum'] - group[f'{target}_rolling_30d_sum'])/15
    group[f'{target}_rolling_45-60d_mean'] = (group[f'{target}_rolling_60d_sum'] - group[f'{target}_rolling_45d_sum'])/15
    group[f'{target}_rolling_14-30d_mean'] = (group[f'{target}_rolling_30d_sum'] - group[f'{target}_rolling_14d_sum'])/16
    group[f'{target}_rolling_1-14d_mean'] = (group[f'{target}_rolling_14d_sum'])/14

    group[f'{price}_rolling_1-3d_mean'] = group[f'{price}_rolling_3d_sum'] / (group[f'{target}_rolling_3d_sum'] + 1)
    group[f'{price}_rolling_3-7d_mean'] = (group[f'{price}_rolling_7d_sum'] - group[f'{price}_rolling_3d_sum']) / (group[f'{target}_rolling_7d_sum'] - group[f'{target}_rolling_3d_sum'] + 1)
    group[f'{price}_rolling_7-14d_mean'] = (group[f'{price}_rolling_14d_sum'] - group[f'{price}_rolling_7d_sum']) / (group[f'{target}_rolling_14d_sum'] - group[f'{target}_rolling_7d_sum'] + 1)
    group[f'{price}_rolling_14-21d_mean'] = (group[f'{price}_rolling_21d_sum'] - group[f'{price}_rolling_14d_sum']) / (group[f'{target}_rolling_21d_sum'] - group[f'{target}_rolling_14d_sum'] + 1)
    group[f'{price}_rolling_21-30d_mean'] = (group[f'{price}_rolling_30d_sum'] - group[f'{price}_rolling_21d_sum']) / (group[f'{target}_rolling_30d_sum'] - group[f'{target}_rolling_21d_sum'] + 1)
    group[f'{price}_rolling_30-45d_mean'] = (group[f'{price}_rolling_45d_sum'] - group[f'{price}_rolling_30d_sum']) / (group[f'{target}_rolling_45d_sum'] - group[f'{target}_rolling_30d_sum'] + 1)
    group[f'{price}_rolling_45-60d_mean'] = (group[f'{price}_rolling_60d_sum'] - group[f'{price}_rolling_45d_sum']) / (group[f'{target}_rolling_60d_sum'] - group[f'{target}_rolling_45d_sum'] + 1)
    group[f'{price}_rolling_14-30d_mean'] = (group[f'{price}_rolling_30d_sum'] - group[f'{price}_rolling_14d_sum']) / (group[f'{target}_rolling_30d_sum'] - group[f'{target}_rolling_14d_sum'] + 1)
    group[f'{price}_rolling_1-14d_mean'] = group[f'{price}_rolling_14d_sum'] / (group[f'{target}_rolling_14d_sum'] + 1)

    # 趋势特征
    group['trend_7d_slope'] = group[target].rolling(7, closed='left').apply(
        lambda x: np.polyfit(np.arange(len(x)), x, 1)[0], raw=True
    )
    
    return group.reset_index(drop=True)

def generate_feature(df_data, prediction_len=30):
    target = 'quantity_ordered'
    platform_id = 'sale_platform'
    serie_id = 'products_id'
    dt_key = 'purchase_date_pst'

    df_all_list = []
    for plat in df_data[platform_id].unique():
        for id in df_data.loc[df_data[platform_id] == plat, serie_id].unique():
            df = df_data.loc[(df_data[platform_id] == plat) & (df_data[serie_id] == id), ]
            df = df.sort_values([serie_id, dt_key])
            df['date'] = pd.to_datetime(df[dt_key])
            # 应用特征生成
            df_features = df.groupby(serie_id, group_keys=False).apply(generate_one_feature).reset_index(drop=True)
            # 构造目标变量
            ys = [7, 14, 21, 30, 60, 90, 120, 180]
            for y_val in ys:
                df_features[f'target_y{y_val}'] = df_features.groupby(serie_id)[target].transform(
                    lambda x: x.rolling(y_val, closed='right').mean().shift(-y_val)
                )
            
            df_features['sale_platform'] = plat

            df_all_list.append(df_features)

    df_sample = pd.concat(df_all_list, axis=0)

    return df_sample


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
    df_valid_series_sample_filter = data[1].copy()
    print('df_valid_series_sample_filter: ', df_valid_series_sample_filter.shape)
    print('df_valid_series_sample_filter: \n', df_valid_series_sample_filter.head())

    # 日期对齐
    df_valid_series_sample_filter = series_align(df_valid_series_sample_filter, platform_id='sale_platform', serie_id='products_id', dt_key='purchase_date_pst')
    print('df_valid_series_sample_filter(after align): ', df_valid_series_sample_filter.shape)
    print('df_valid_series_sample_filter(after align): \n', df_valid_series_sample_filter.head())

    # 处理大促
    #df_valid_series_sample_filter['origin_quantity_ordered'] = df_valid_series_sample_filter['quantity_ordered']
    missing_value_columns = ['quantity_ordered', 'item_price', 'net_sale', 'promotion_discount', 'refund',
                             'shipping_price_discount', 'item_price_unit', 'net_sale_price_unit', 
                             'sessions', 'page_views'
                            ]
    for col in missing_value_columns:
        df_valid_series_sample_filter.loc[df_valid_series_sample_filter['flag_promotion_day']==True, col] = np.nan
    
    # 处理库存异常

    # 缺失值填充
    df_valid_series_sample_filter = df_valid_series_sample_filter.sort_values(
        by=['sale_platform', 'products_id', 'purchase_date_pst'], ascending=[True, True, True]
    )
    other_columns = ['first_level_category_name', 'secondary_category_name', 'seasonal']
    for col in missing_value_columns + other_columns:
        df_valid_series_sample_filter[col] = (
            df_valid_series_sample_filter
            .groupby(['sale_platform', 'products_id'])[col]
            .transform(lambda x: x.ffill().bfill())
        )
    print('df_valid_series_sample_filter(after filling missing value): ', df_valid_series_sample_filter.shape)
    print('df_valid_series_sample_filter(after filling missing value): \n', df_valid_series_sample_filter.head())
    
    # 针对每一个商品id每一个时间生成样本
    df_valid_series_sample_model = generate_feature(df_valid_series_sample_filter)
    print('df_valid_series_sample_model: ', df_valid_series_sample_model.shape)
    print('df_valid_series_sample_model: \n', df_valid_series_sample_model.head())
    
    # 清洗无效样本
    # df_valid_series_sample_model = df_valid_series_sample_model.dropna(subset=['target'])
    # print('df_valid_series_sample_model(filter invalid sample): ', df_valid_series_sample_model.shape)
    # print('df_valid_series_sample_model(filter invalid sample): \n', df_valid_series_sample_model.head())

    print('feature engineering task finish')

    return (df_valid_series_sample_model, df_valid_series_sample_filter, data[1])

@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
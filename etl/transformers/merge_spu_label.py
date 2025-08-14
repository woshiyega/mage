import pandas as pd 
import numpy as np
import re
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix, classification_report


if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

def get_review_result(r, label_map, key='SPU', v_key = 'diff_weeks_spu', label_key = 'label_y'):
    if r[key] not in label_map:
        return r[label_key], 0
    label_map_result = label_map[r[key]]
    #print(label_map_result)
    diff_weeks = r[v_key]
    default_label = r[label_key]
    
    flag = 0
    l = default_label
    if len(label_map_result) > 0:
        for (k, v) in label_map_result.items():
            start, end = parse_interval(v)
            #print(diff_weeks, start, end, k, v)
            if (diff_weeks >= start) and (diff_weeks < end):
                l = k
                flag = 1
                break
    
    return l, flag

def parse_interval(interval_str):
    # 正则表达式匹配区间端点，包括无穷大的情况
    pattern = r'\[(\d+),(\d+|\+?)\)'
    match = re.match(pattern, interval_str)
    
    if match:
        # 提取端点数值，去除可能的空格并转换为整数
        # 检查是否匹配到左端点
        if match.group(1):
            start = int(match.group(1))
        else:
            start = float('-inf')
        
        # 检查是否匹配到右端点
        if match.group(2).endswith('+'):
            end = float('inf')
        else:
            end = int(match.group(2) if match.group(2) else float('inf'))
        
        return start, end
    else:
        #raise ValueError("Invalid interval format")
        return float('inf'), -float('inf')

@transformer
def transform(data, data_2, data_3, data_4, data_5, *args, **kwargs):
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
    df_spu_label_rule_human_v2_t = data
    df_spu_manager = data_3
    df_spu_label_rule_human_v2_t = pd.merge(df_spu_label_rule_human_v2_t, df_spu_manager, left_on='SPU', right_on='spu', how='left')
    df_spu_label_rule_human_v2_t = df_spu_label_rule_human_v2_t.drop(columns=['spu', 'cnt'])
    df_spu_status_human_data = data_4
    df_spu_label_rule_human_v2_t = pd.merge(df_spu_label_rule_human_v2_t, df_spu_status_human_data, on='SPU', how='left')
    df_spu_label_rule_human_v2_t['spu_status'] = df_spu_label_rule_human_v2_t.apply(lambda r: str('' if pd.isna(r['spu_status']) else r['spu_status']), axis=1)
    
    df_lifecycle_spu_label_human_review = data_2
    spu_label_map_t = {}
    lifetype_map = {'导入期':0, '成长期':1, '成熟期':2, '衰退期':3}
    for spu_id in df_lifecycle_spu_label_human_review['SPU'].unique():
        #print(spu_id)
        temp_map = {}
        for col in ['导入期', '成长期', '成熟期', '衰退期']:
            item = df_lifecycle_spu_label_human_review.loc[df_lifecycle_spu_label_human_review['SPU'] == spu_id, col]
            v = item.isna()
            if not v.values[0]:
                temp_map[lifetype_map[col]] = item.values[0]
        spu_label_map_t[spu_id] = temp_map
    print('spu_label_map_t: ', len(spu_label_map_t))
    #print('spu_label_map_t:\n ', spu_label_map_t)
    spu_label_map = spu_label_map_t
    
    df_spu_label_rule_human_v2_t['label_y_review'] = df_spu_label_rule_human_v2_t.apply(lambda r: get_review_result(r, spu_label_map, 'SPU', 'diff_weeks_spu', 'label_y')[0], axis=1)
    df_spu_label_rule_human_v2_t['label_y_review_flag'] = df_spu_label_rule_human_v2_t.apply(lambda r: get_review_result(r, spu_label_map, 'SPU', 'diff_weeks_spu', 'label_y')[1], axis=1)
    label_d2s_map = {0:'导入期', 1:'成长期', 2:'成熟期', 3:'衰退期'}
    df_spu_label_rule_human_v2_t['label_review'] = df_spu_label_rule_human_v2_t.apply(lambda r: label_d2s_map[r['label_y_review']], axis=1)
    # 计算label_review的当下阶段
    df_spu_label_rule_human_v2_t['current_stage_label_y_review'] = df_spu_label_rule_human_v2_t.groupby('SPU')['label_y_review'].transform('max')
    df_spu_label_rule_human_v2_t['current_stage_label_review'] = df_spu_label_rule_human_v2_t.apply(lambda r: label_d2s_map[r['current_stage_label_y_review']], axis=1)
    
    print('整体准确性评估')
    accuracy = accuracy_score(df_spu_label_rule_human_v2_t['label_review'].astype(str), df_spu_label_rule_human_v2_t['label'].astype(str))
    print(f'Accuracy: {accuracy:.4f}')
    print(confusion_matrix(df_spu_label_rule_human_v2_t['label_review'].astype(str), df_spu_label_rule_human_v2_t['label'].astype(str)))
    print(classification_report(df_spu_label_rule_human_v2_t['label_review'].astype(str), df_spu_label_rule_human_v2_t['label'].astype(str)))

    print('人工标注准确性评估')
    df_spu_label_rule_human_v2_t0 = df_spu_label_rule_human_v2_t.loc[df_spu_label_rule_human_v2_t['label_y_review_flag']==1, ]
    accuracy = accuracy_score(df_spu_label_rule_human_v2_t0['label_review'].astype(str), df_spu_label_rule_human_v2_t0['label'].astype(str))
    print(f'Accuracy: {accuracy:.4f}')
    print(confusion_matrix(df_spu_label_rule_human_v2_t0['label_review'].astype(str), df_spu_label_rule_human_v2_t0['label'].astype(str)))
    print(classification_report(df_spu_label_rule_human_v2_t0['label_review'].astype(str), df_spu_label_rule_human_v2_t0['label'].astype(str)))

    df_gross_profit_spu = data_5
    df_product_lifecycle_spu_label_t = df_spu_label_rule_human_v2_t[['SPU', 'diff_weeks_spu', 'start_date', 'end_date']]
    df_gross_profit_spu_t = df_gross_profit_spu[['SPU', 'start_date_dt', 'daily_quantity', 'daily_sales', 'daily_refund', \
    'daily_gross_profit','daily_cost', 'daily_price']]
    merged_df = df_product_lifecycle_spu_label_t.merge(df_gross_profit_spu_t, on='SPU')
    # 过滤出 dt 在 start_date 和 end_date 之间的数据
    filtered_df = merged_df[(merged_df['start_date_dt'] >= merged_df['start_date']) & (merged_df['start_date_dt'] <= merged_df['end_date'])]
    # 分组聚合
    result = filtered_df.groupby(['SPU', 'diff_weeks_spu', 'start_date', 'end_date'], as_index=False)[['daily_quantity', 'daily_sales',
    'daily_refund', \
    'daily_gross_profit','daily_cost']].sum()
    result_price = filtered_df.groupby(['SPU', 'diff_weeks_spu', 'start_date', 'end_date'], as_index=False)['daily_price'].mean()
    result = result.merge(result_price, on=['SPU', 'diff_weeks_spu', 'start_date', 'end_date'])
    result['gross_rate'] = result['daily_gross_profit']/result['daily_sales']
    print('result: ', result.shape)
    print('result: ', result.head())

    df_product_lifecycle_spu_label_merge_gross_profit = df_spu_label_rule_human_v2_t.merge(result, on=['SPU', 'diff_weeks_spu', 'start_date', 'end_date'], how='left')
    df_product_lifecycle_spu_label_merge_gross_profit['lifecycle_status'] = df_product_lifecycle_spu_label_merge_gross_profit.apply(lambda r: product_lifecycle_status_review(r['diff_weeks_spu'], r['label_y'], r['gross_rate']), axis=1)
    print('df_product_lifecycle_spu_label_merge_gross_profit: ', df_product_lifecycle_spu_label_merge_gross_profit.shape)
    print('df_product_lifecycle_spu_label_merge_gross_profit: ', df_product_lifecycle_spu_label_merge_gross_profit.head())

    return df_spu_label_rule_human_v2_t, df_product_lifecycle_spu_label_merge_gross_profit


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

def product_lifecycle_status_review(diff_weeks, label_y, gross_rate):
    status = '正常'
    if label_y == 0:
        if diff_weeks > 9:
            status = '不正常-导入期过长'
            if gross_rate < 0.1:
                status = '不正常-导入期过长且毛利不达标'
        else:
            if gross_rate < 0.1:
                status = '不正常-导入期毛利不达标'
    if label_y == 1:
        if diff_weeks > 24:
            status = '不正常-成长期过长'
            if gross_rate < 0.1:
                status = '不正常-成长期过长且毛利不达标'
        else:
            if gross_rate < 0.1:
                status = '不正常-成长期毛利不达标'
    if label_y == 2:
        if diff_weeks > 35:
            status = '不正常-成熟期过长'
            if gross_rate < 0:
                status = '不正常-成熟期过长且毛利不达标'
        else:
            if gross_rate < 0:
                status = '不正常-成熟期毛利不达标'
    if label_y == 3:
        if gross_rate < 0:
                status = '不正常-衰退期毛利不达标'
    
    return status 
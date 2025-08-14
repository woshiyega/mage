import pandas as pd 
import numpy as np

if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

promotion_date_list = ['2022-07-12','2022-07-13','2022-11-25','2022-11-28','2022-10-11','2022-10-12',
                       '2023-07-11','2023-07-12','2023-11-24','2023-11-27','2023-10-10','2023-10-11',
                       '2024-07-16','2024-07-17','2024-11-29','2024-12-02','2024-10-10','2024-10-11',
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
    df_itemid_index_check = data[0]
    print(df_itemid_index_check.shape)
    df_amazon_final_filter_analysis = data[1]
    print(df_amazon_final_filter_analysis.shape)

    label_d2s_map = {-1:'导入期', 0:'导入期', 1:'成长期', 2:'成熟期', 3:'衰退期'}
    df_itemid_label_compute_v2 = []
    pid_list = df_itemid_index_check['PID'].unique()
    for val in pid_list:
        item_id = val #'P100257080' #'P100257096' #'P100257142' #'P100296070'
        print(f'item_id: {item_id}')
        df_itemid_index_check_test_v2 = df_itemid_index_check.loc[df_itemid_index_check['PID'] == item_id, ]
        
        for itemid in df_itemid_index_check_test_v2['PID'].unique():
            df_item = lifecycle_label_rule_v2(df_itemid_index_check_test_v2, itemid, item_key='PID', diff_week_key='diff_weeks_goods',
                                            is_smooth=True, promotion_dates=promotion_date_list)
            df_item['current_stage'] = df_item['label_y'].max()
            df_item['current_stage_name'] = df_item.apply(lambda r: label_d2s_map[r['current_stage']], axis=1)

            df_itemid_label_compute_v2.append(df_item)
            
    df_itemid_label_rule_human_v2 = pd.concat(df_itemid_label_compute_v2, axis=0)

    print('df_itemid_label_rule_human_v2: ', df_itemid_label_rule_human_v2.shape)
    print('df_itemid_label_rule_human_v2:\n ', df_itemid_label_rule_human_v2.head())

    return df_itemid_label_rule_human_v2


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

def lifecycle_label_rule_v2(df, item_id, item_key='商品ID/组合ID', diff_week_key='diff_weeks_goods', 
                            quantity_key='quantity', price_key='item_price', start_skip_weeks=5, is_smooth=True, 
                            promotion_dates=None):
    df_item = df.loc[df[item_key] == item_id, ].sort_values(by=diff_week_key, ascending=True)
    df_item['label'] = 'NOLABEL'
    df_item['label_y'] = -1
    print('df_item: ', df_item.shape)

    quantity_prev = list(df_item.loc[df_item[diff_week_key] < 0, quantity_key].values)
    price_prev = list(df_item.loc[df_item[diff_week_key] < 0, price_key].values)
    promotion_flag_prev = [0] * len(quantity_prev)
    print('quantity_prev_len: ', len(quantity_prev))

    df_item.loc[(df_item[diff_week_key] < 0), ['label']] = '导入期'
    df_item.loc[(df_item[diff_week_key] < 0), ['label_y']] = 0
    
    df_item_t = df_item.loc[df_item[diff_week_key] >= 0, ]
    diff_weeks = df_item_t[diff_week_key].values
    quantity = df_item_t[quantity_key].values
    price = df_item_t[price_key].values
    start_date = df_item_t['start_date'].values
    end_date = df_item_t['end_date'].values
    seq_len = df_item_t.shape[0]
    print('df_item_t: ', df_item_t.shape)

    try:
        
        end_luanch_week = diff_weeks[0]
        df_item.loc[(df_item[diff_week_key] <= end_luanch_week), ['label']] = '导入期'
        df_item.loc[(df_item[diff_week_key] <= end_luanch_week), ['label_y']] = 0
        
        start_growth_week_list = []
        start_mature_week_list = []
        start_decline_week_list = []
        start_n = 1
        current_label_y = 0
        label_list = [current_label_y]*start_n
        current_label = current_label_y
        mature_last_week = 0
        n_skip_weeks = start_skip_weeks

        # 基本销量
        base_quantity = [np.inf for i in range(len(quantity))]
        for i in range(0, len(quantity)):
            sub_quantity = quantity[0:i+1]
            std_q = np.std(sub_quantity)
            v = sub_quantity <= std_q * 2 # 去掉离群点
            x = np.mean([sub_quantity[k] for k in range(len(v)) if v[k]==True])
            if not np.isnan(x):
                base_quantity[i] = x
        #print(base_quantity)
        
        # 加入平滑
        quantity_tmp = [quantity[i] for i in range(len(quantity))]
        smooth_quantity = [quantity[i] for i in range(len(quantity))]
        smooth_price = [price[i] for i in range(len(price))]
        promotion_flag = [0 for i in range(len(quantity))]
        if is_smooth:
            for i in range(0, seq_len):
                f, dt = get_promotion_date(start_date[i], end_date[i], promotion_dates)
                if f == True:
                    promotion_flag[i] = 1
                    if (i == 0):
                        quantity_tmp[i] = quantity_tmp[np.min([i+1, seq_len-1])]
                    if (i == seq_len-1):
                        quantity_tmp[i] = quantity_tmp[np.max([i-1, 0])]
                    if ((i > 0) and (i < seq_len-1)):
                        quantity_tmp[i] = np.mean([quantity_tmp[np.max([0,i-1])], quantity_tmp[np.min([i+1, seq_len-1])]])
                   
            for i in range(start_n, seq_len):
                smooth_quantity[i] = np.mean(quantity_tmp[np.max([0,i-2]):np.min([i+3, seq_len])])
                std_q = np.std(quantity_tmp[np.max([0,i-2]):np.min([i+3, seq_len])])
                diff = smooth_quantity[i] - smooth_quantity[i-1]
                if  diff > (3*std_q):
                    smooth_quantity[i] = smooth_quantity[i-1] + 3*std_q
                if diff < -(3*std_q):
                    smooth_quantity[i] = smooth_quantity[i-1] - 3*std_q

                # smooth_price[i] = np.mean(price[np.max([0,i-2]):np.min([i+3, seq_len])])
                # std_p = np.std(price[np.max([0,i-2]):np.min([i+3, seq_len])])
                # diff_p = smooth_price[i] - smooth_price[i-1]
                # if  diff_p > (3*std_p):
                #     smooth_price[i] = smooth_price[i-1] + 3*std_p
                # if diff_p < -(3*std_p):
                #     smooth_price[i] = smooth_price[i-1] - 3*std_p

        print('begin label....')
        for i in range(start_n, seq_len - n_skip_weeks):
            #print(f'i: {i}, week: {diff_weeks[i]}, quantity: {quantity[i]}, price: {price[i]}')
            weeks_pass = diff_weeks[i]
            curr_quantity = smooth_quantity[i]
            curr_price = smooth_price[i]

            price_wow = [smooth_price[i+i0]/smooth_price[i+i0-1]-1 for i0 in range(1,n_skip_weeks)]
            #print(f'price_wow: {price_wow}')
            price_wow_max = np.max(np.abs(price_wow))
            #print(f'price_wow_max: {price_wow_max:.4f}')
            price_3w_ahead = [smooth_price[i+i0] for i0 in range(1,n_skip_weeks)]
            #print(f'price_3w_ahead: {price_3w_ahead}')
            curr_price_3w_ahead = smooth_price[i+3]
            curr_price_3w_wow = curr_price_3w_ahead / curr_price - 1            
            #print(f'curr_price_wow:{curr_price_3w_wow:.4f}')
            
            quantity_wow = [smooth_quantity[i+i0]/smooth_quantity[i+i0-1]-1 for i0 in range(1,n_skip_weeks)]
            #print(f'quantity_wow: {quantity_wow}')
            quantity_wow_min = np.min(quantity_wow)
            #quantity_wow_min = np.max(np.abs(quantity_wow))
            #print(f'quantity_wow_min: {quantity_wow_min}')
            quantity_3w_ahead = [smooth_quantity[i+i0] for i0 in range(1,n_skip_weeks)]
            #print(f'quantity_3w_ahead: {quantity_3w_ahead}')
            quantity_3w_ahead_max = np.max(quantity_3w_ahead)
            #print(f'quantity_3w_ahead_max:{quantity_3w_ahead_max}')
            quantity_ratio = [smooth_quantity[i+i0]/curr_quantity-1 for i0 in range(1,n_skip_weeks)]
            quantity_ratio_min = np.min(quantity_ratio)
            #print('quantity_ratio_min:', quantity_ratio_min)

            # 未来5周的总涨幅
            quantity_ratio_future_n = smooth_quantity[np.min([i+n_skip_weeks,len(smooth_quantity)-1])]/curr_quantity - 1 
            #print('quantity_ratio_future_n:', quantity_ratio_future_n)
            # 过去四周的销量
            quantity_ratio_past_n = [smooth_quantity[np.max([0, i-i0])]/smooth_quantity[np.max([0, i-i0-1])]-1 for i0 in range(0,n_skip_weeks-1)]
            quantity_ratio_past_n_max = np.max(np.abs(quantity_ratio_past_n))
            #print('quantity_ratio_past_n: ', quantity_ratio_past_n)

            # 成长期判断
            if base_quantity[np.max([0,i-1])] == np.inf:
                flag_base = False
            else:
                flag_base = smooth_quantity[i:np.min([i+3, len(smooth_quantity)-1])] > base_quantity[np.max([0,i-1])] * 1.1
            #print('flag_base: ', flag_base)
            len_flag_base = np.min([i+3, len(smooth_quantity)-1]) - i
            #print('len_flag_base: ', len_flag_base)
            
            len_quantity_ratio = len(quantity_ratio)
            len_quantity_ratio_1 = np.max([0, len_quantity_ratio-1])
            if (curr_price_3w_wow >= -0.3) and (quantity_ratio[len_quantity_ratio_1] >= 0.5) and (quantity_ratio[0] > 0) and (np.sum(flag_base) == len_flag_base):
                start_growth_week_list.append(weeks_pass)
                current_label = 1
            # 成熟期判断
            if ((quantity_ratio[len_quantity_ratio_1] < 0.3)) and ((quantity_ratio[0] < 0.1)) and (price_wow_max < 0.05):
                start_mature_week_list.append(weeks_pass)
                current_label = 2
                mature_last_week += 1
            # 衰退期判断
            if (((quantity_ratio[len_quantity_ratio_1] < -0.3) or (quantity_ratio_future_n < -0.5)) and (quantity_ratio[0] < 0) and (price_wow[0] < 0) 
                and ((quantity_ratio_past_n_max <= 0.05))
               ):
                start_decline_week_list.append(weeks_pass)
                current_label = 3
                mature_last_week = 0
                
            if (current_label > current_label_y) and (current_label == current_label_y+1):
                current_label_y = current_label
                
            label_list.append(current_label_y)

        ## 用最后一个标签补全剩余的
        other = list(np.repeat(0, df_item.shape[0] - df_item_t.shape[0]))
        label_list = other + label_list + list(np.repeat(label_list[-1], seq_len - len(label_list)))

        df_item['label_y'] = label_list
        df_item['label'] = df_item.apply(lambda r: '导入期' if (r['label_y']==0) else '成长期' if ((r['label_y'] == 1)) else '成熟期' if ((r['label_y'] == 2)) else '衰退期' if ((r['label_y'] == 3)) else 'NOLABEL', axis=1) 
        df_item['smooth_quantity'] = quantity_prev + smooth_quantity
        df_item['smooth_price'] = price_prev + smooth_price
        df_item['promotion_flag'] = promotion_flag_prev + promotion_flag
        
        print(f'start_growth_week_list: {start_growth_week_list}')
        print(f'start_mature_week_list: {start_mature_week_list}')
        print(f'start_decline_week_list: {start_decline_week_list}')
        
    except:
        print(f'item_id: {item_id} labeling error.')
            
    return df_item
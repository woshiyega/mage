import io
import pandas as pd
import requests
from clickhouse_driver import Client

if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

def my_getdata_clickhouse(query):
    client = Client(
    host='192.168.31.61',
    port=19000,
    user='ads',
    password='ads@rsjc1234',
    #database='rs_dw'
    )
        
    data = client.execute(query)
    
    # Convert to pandas DataFrame
    df = pd.DataFrame(data)
    
    # Close connection
    client.disconnect()
    
    return df

@data_loader
def load_data_from_api(*args, **kwargs):
    """
    Template for loading data from API
    """
    # url = ''
    # response = requests.get(url)
    # return pd.read_csv(io.StringIO(response.text), sep=',')
    # query = """
    #     SELECT 
    #         `备注`,
    #         `SPU`,
    #         `导入期`,
    #         `成长期`,
    #         `成熟期`,
    #         `衰退期`,
    #         `财务判断现有生命周期`,
    #         `机器判断最后生命周期`,
    #         `是否淘汰`,
    #         `是否和财务判断一致`,
    #         `dt_label`
    #     FROM rs_ads.product_lifecycle_spu_label_human_review;
    # """
    # df_lifecycle_spu_label_human_review = my_getdata_clickhouse(query)
    # df_lifecycle_spu_label_human_review.columns = ['备注', 'SPU', '导入期', '成长期', '成熟期', '衰退期', '财务判断现有生命周期', '机器判断最后生命周期', '是否淘汰', '是否和财务判断一致', 'dt_label']
    
    query = """
        SELECT 
            `SPU`,
            `导入期`,
            `成长期`,
            `成熟期`,
            `衰退期`,
            `当前阶段`,
            `当前状态`,
            `反馈人`,
            `修改意见`,
            `备注`,
            `dt_label`
        FROM rs_ads.product_lifecycle_spu_label_human_review_v2;
    """
    df_lifecycle_spu_label_human_review = my_getdata_clickhouse(query)
    df_lifecycle_spu_label_human_review.columns = ['SPU', '导入期', '成长期', '成熟期', '衰退期', '当前阶段', '当前状态', '反馈人', '修改意见', '备注', 'dt_label']
    
    
    dt_label_max = df_lifecycle_spu_label_human_review['dt_label'].max()
    df_lifecycle_spu_label_human_review = df_lifecycle_spu_label_human_review.loc[df_lifecycle_spu_label_human_review['dt_label'] == dt_label_max, ]
    print('df_lifecycle_spu_label_human_review: ', df_lifecycle_spu_label_human_review.shape)
    print('df_lifecycle_spu_label_human_review:\n', df_lifecycle_spu_label_human_review.head())

    return df_lifecycle_spu_label_human_review

@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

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

    query = """
        SELECT DISTINCT 
            `a.sales_channel` AS sales_channel, 
            `a.sale_platform` AS sale_platform, 
            `a.shop_name` AS shop_name, 
            `a.purchase_date_pst` AS purchase_date_pst, 
            `a.order_id` AS order_id, 
            `a.status` AS status, 
            `a.platform_status` AS platform_status, 
            `a.msku` AS msku, 
            `a.quantity_ordered` AS quantity_ordered, 
            `a.currency_code` AS currency_code, 
            `a.item_price` AS item_price, 
            `a.net_sale` AS net_sale, 
            `a.net_sale_wo_refund` AS net_sale_wo_refund, 
            `a.net_user_pay` AS net_user_pay, 
            `a.shipping_price` AS shipping_price, 
            `a.shipping_price_platform_discount` AS shipping_price_platform_discount, 
            `a.w_shipping_price_platform_discount` AS w_shipping_price_platform_discount, 
            `a.shipping_price_seller_discount` AS shipping_price_seller_discount, 
            `a.platform_discount` AS platform_discount, 
            `a.refund` AS refund, 
            `a.user_pay` AS user_pay, 
            `a.tax` AS tax, 
            `a.discount_fee` AS discount_fee, 
            `a.ratio` AS ratio, 
            `a.promotion_discount` AS promotion_discount, 
            `b.MSKU` AS MSKU, 
            `b.SPU` AS SPU, 
            `b.商品ID/组合ID` AS PID, 
            `b.名称` AS pid_name, 
            `c.seller_sku` AS seller_sku, 
            `c.add_date` AS add_date
        FROM rs_ads.sale_order_detail_spu_lifecycle_amazon_plus_allmapping_new
        WHERE (`a.msku` IS NOT NULL AND `a.quantity_ordered` IS NOT NULL AND `a.purchase_date_pst` IS NOT NULL);
    """
    
    df_sale_order_detail_spu_lifecycle_amazon_plus = my_getdata_clickhouse(query)
    df_sale_order_detail_spu_lifecycle_amazon_plus.columns = [
        'sales_channel', 'sale_platform', 'shop_name', 'purchase_date_pst', 
        'order_id', 'status', 'platform_status', 'msku', 'quantity_ordered', 
        'currency_code', 'item_price', 'net_sale', 'net_sale_wo_refund', 
        'net_user_pay', 'shipping_price', 'shipping_price_platform_discount',
        'w_shipping_price_platform_discount', 'shipping_price_seller_discount',
        'platform_discount', 'refund', 'user_pay', 'tax', 'discount_fee', 
        'ratio', 'promotion_discount', 'MSKU', 'SPU', 'PID', 'pid_name', 'seller_sku',
        'add_date'
    ]
    df_sale_order_detail_spu_lifecycle_amazon_plus['purchase_date_pst'] = df_sale_order_detail_spu_lifecycle_amazon_plus['purchase_date_pst'].astype(str)
    df_sale_order_detail_spu_lifecycle_amazon_plus['add_date'] = df_sale_order_detail_spu_lifecycle_amazon_plus['add_date'].astype(str)
    df_sale_order_detail_spu_lifecycle_amazon_plus['quantity_ordered'] = df_sale_order_detail_spu_lifecycle_amazon_plus['quantity_ordered'].fillna(0)
    df_sale_order_detail_spu_lifecycle_amazon_plus['quantity_ordered'] = df_sale_order_detail_spu_lifecycle_amazon_plus['quantity_ordered'].astype(int)

    print('df_sale_order_detail_spu_lifecycle_amazon_plus: ', df_sale_order_detail_spu_lifecycle_amazon_plus.shape)
    print('df_sale_order_detail_spu_lifecycle_amazon_plus:\n ', df_sale_order_detail_spu_lifecycle_amazon_plus.head())

    return df_sale_order_detail_spu_lifecycle_amazon_plus


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

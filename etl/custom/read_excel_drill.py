from mage_ai.settings.repo import get_repo_path
from mage_ai.io.config import ConfigFileLoader
from mage_ai.io.s3 import S3
from os import path

if 'custom' not in globals():
    from mage_ai.data_preparation.decorators import custom
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from minio import Minio
import io
import os
import pandas as pd

@custom
def transform_custom(data, *args, **kwargs):
    client = Minio(
      '192.168.31.55:60005',
      secure=False,
      access_key= '8hKoHFJY1yASAd62a4r2', #  
      secret_key= 'J0K3XXTDThHgFuC0nId7YpCKY809CqMPct0BeVnd', # 
      )
    #bigdata/refund/Wayfair
    objects = client.list_objects('bigdata','Wayfair-运营表现月度数据','Option Drill Down')

    # print(data)
    results = []
    if len(data) == 0:
        return None
    col=data.iloc[:,0]
    list_file_name = col.values
    if len(list_file_name) == 0:
        return None
    for obj in objects:
        if ('xlsx' in obj.object_name) and ('Option Drill Down' in obj.object_name) and (obj.object_name in list_file_name):
            try:
                d = client.get_object('bigdata', obj.object_name)
                data_io = io.BytesIO()
                data_io.write(d.read())
                data_io.seek(0)
                df = pd.read_excel(data_io,header = 0,names=['reporting_month','supplier_part_id','supplier_part_number','brand_catalog','wayfair_sku','product_name','class_name','total_revenue','total_revenue_mom','total_revenue_yoy','total_revenue_b2b','total_revenue_premium_brands','total_orders','total_orders_b2b','total_orders_premium_brands','units_sold','units_sold_b2b','units_sold_premium_brands','sessions','sessions_mom','sessions_yoy','sessions_percentage_b2b','unit_session_percentage','unit_session_percentage_b2b','add_to_cart_rate','conversion_rate','order_to_delivery_stated','order_to_delivery_actual','fill_rate_supplier','actual_lost_sales','option_combination_image_coverage','required_tag_coverage','sponsored_product_impressions_sku_level','sponsored_product_clicks_sku_level','sponsored_product_average_daily_spend_sku_level','sponsored_product_total_spend_sku_level','sponsored_product_attributed_revenue_sku_level','sponsored_product_attributed_orders_sku_level','sponsored_product_cost_per_click_sku_level','sponsored_product_return_on_ad_spend_revenue_sku_level','sponsored_product_return_on_ad_spend_retail_sales_sku_level'])
                # print(df)
                df['reporting_month'] = df['reporting_month'].str.replace('Jan ', '01')
                df['reporting_month'] = df['reporting_month'].str.replace('Feb ', '02')
                df['reporting_month'] = df['reporting_month'].str.replace('Mar ', '03')
                df['reporting_month'] = df['reporting_month'].str.replace('Apr ', '04')
                df['reporting_month'] = df['reporting_month'].str.replace('May ', '05')
                df['reporting_month'] = df['reporting_month'].str.replace('Jun ', '06')
                df['reporting_month'] = df['reporting_month'].str.replace('Jul ', '07')
                df['reporting_month'] = df['reporting_month'].str.replace('Aug ', '08')
                df['reporting_month'] = df['reporting_month'].str.replace('Sep ', '09')
                df['reporting_month'] = df['reporting_month'].str.replace('Oct ', '10')
                df['reporting_month'] = df['reporting_month'].str.replace('Nov ', '11')
                df['reporting_month'] = df['reporting_month'].str.replace('Dec ', '12')
                results.append(df)

     
            except Exception as e:
                pass  
    
    if len(results) > 0:
    
        result_data = pd.concat(results)

        return result_data

    else:
        return None


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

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
        if ('xlsx' in obj.object_name) and ('Detailed Listing Health' in obj.object_name) and (obj.object_name in list_file_name):
            try:
                d = client.get_object('bigdata', obj.object_name)
                data_io = io.BytesIO()
                data_io.write(d.read())
                data_io.seek(0)
                df = pd.read_excel(data_io,header = 0,names=['reporting_month'
                ,'supplier_part_number','composite_part_number','component_part_number'
                ,'manufacturer_part_number','composite_manufacturer_part_number'
                ,'component_manufacturer_part_number','product_class','wayfair_sku'
                ,'wayfair_brand','product_name','premium_brand_strategic_item'
                ,'premium_brand_strategic_item_health','exclusivity_violation'
                ,'revenue','unit_sold','total_impressions','impression_percentile_by_class'
                ,'impression_rank_by_class','unique_visits','conversion_rate'
                ,'class_conversion_rate','percent_required_tags_completed'
                ,'percent_recommended_tags_completed','tag_health','full_product_image'
                ,'image_health','castlegate_target_status','availability_rate'
                ,'availability_health','percent_fast_delivery_badging'
                ,'median_estimated_delivery_days','delivery_speed_health'
                ,'lifetime_review_count','lifetime_average_customer_review_rating'
                ,'review_count_health','review_rating_health','price_competitiveness_health'
                ,'incidents_and_returns_protection_level','incidents_and_returns_health'])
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

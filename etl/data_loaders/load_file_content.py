from mage_ai.settings.repo import get_repo_path
from mage_ai.io.config import ConfigFileLoader
from mage_ai.io.s3 import S3
from minio import Minio
import pandas as pd
from datetime import datetime
from io import BytesIO
from os import path
if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

@data_loader
def load_from_s3_bucket(*args, **kwargs):
    """
    Template for loading data from a S3 bucket.
    Specify your configuration settings in 'io_config.yaml'.

    Docs: https://docs.mage.ai/design/data-loading#s3
    
    """
    client = Minio(
    "192.168.31.55:60005",  # MinIO服务器地址
    access_key="F8oNjuelR3bNTTDqanLs",  # 访问密钥
    secret_key="nHf5C1wHxC9CRitidgFnNtilC2iN3RJiskPpsEcB",  # 秘密密钥
    secure=False  # 是否使用HTTPS
    )

    bucket_name = 'bigdata'
    object_name = 'Weekly_price_report/wayfair/Pricing_export_cost_stack_report_July2024_08-30-2024_08-12-55.xlsx'
    
    response = client.get_object(bucket_name, object_name)
    excel_file = BytesIO(response.read())
        # 用pandas读取Excel数据
    df = pd.read_excel(excel_file, engine='openpyxl',skiprows=[0])
    percent_columns = ['WSC MarketCompetitiveness Percentile', 'ShipCost MarketCompetitiveness Percentile', 'IncidentsAndReturnCost MarketCompetitiveness Percentile']
    
    for col in percent_columns:
      if col in df.columns:
        # 将数值乘以 100
          df[col] = (df[col] * 100).map('{:.2f}%'.format)

    column_mapping = {
                'Report Week': 'report_week',
                'BrandCatalog': 'brandcatalog',
                'SKU': 'sku',
                'Display Sku': 'display_sku',
                'SupplierPart Number': 'supplierpart_number',
                'ManufacturerPart Number': 'manufacturerpart_number',
                'Class Name': 'class_name',
                'Supplier ID': 'supplier_id',
                'Supplier Name': 'supplier_name',
                'Is CG': 'is_cg',
                'Ship Class': 'ship_class',
                'Product Status': 'product_status',
                'SKU LaunchMonth': 'sku_launchmonth',
                'Brand Type': 'brand_type',
                'Is InExclusivity Program': 'is_inexclusivity_program',
                'QuantitySold L90D': 'quantitysold_l90d',
                'WSC L90D': 'wsc_l90d',
                'QuantitySold L12M': 'quantitysold_l12m',
                'WSC L12M': 'wsc_l12m',
                'Retail Price': 'retail_price',
                'Tax And Duties': 'tax_and_duties',
                'Retail Price Net': 'retail_price_net',
                'Base Cost': 'base_cost',
                'WholesaleCost': 'wholesalecost',
                'Ship Outbound Cost': 'ship_outbound_cost',
                'Ship Other Cost': 'ship_other_cost',
                'Incident And Return Cost': 'incident_and_return_cost',
                'Rebate': 'rebate',
                'Product Allowance Cost': 'product_allowance_cost',
                'Other Handling Cost': 'other_handling_cost',
                'Total Cost': 'total_cost',
                'B2C Discount': 'b2c_discount',
                'CG Markdown': 'cg_markdown',
                'WSC MarketCompetitiveness Percentile': 'wsc_marketcompetitiveness_percentile',
                'ShipCost MarketCompetitiveness Percentile': 'ship_marketcompetitiveness_percentile',
                'IncidentsAndReturnCost MarketCompetitiveness Percentile': 'incidentsAndreturncost_marketcompetitiveness_percentile'
            }
    df.rename(columns=column_mapping, inplace=True)
    if 'report_week' in df.columns:
      df['report_week'] = pd.to_datetime(df['report_week'], errors='coerce')
      df['report_week'] = df['report_week'].dt.strftime('%Y-%m-%d')
    return df

    


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

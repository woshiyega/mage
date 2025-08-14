from mage_ai.settings.repo import get_repo_path
from mage_ai.io.config import ConfigFileLoader
from mage_ai.io.s3 import S3
from minio import Minio
import pandas as pd
from datetime import datetime
import csv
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
        "192.168.31.55:60005",
        access_key="F8oNjuelR3bNTTDqanLs",
        secret_key="nHf5C1wHxC9CRitidgFnNtilC2iN3RJiskPpsEcB",
        secure=False 
    )
    bucket_name = 'bigdata'
    object_name = 'customer_complaint_daily/Wayfair/Images-data-2024-04-23-to-2024-10-23.csv'

    response = client.get_object(bucket_name, object_name)
    excel_file = BytesIO(response.read())

    df = pd.read_csv(excel_file, dtype=str, encoding='utf-8')
    
    column_mapping = {
        'PO Number':'po_number',
        'Wayfair SKU':'wayfair_sku',
        'Product ID':'product_id',
        'Delivery Date':'delivery_date',
        'Incident Type':'incident_type',
        'Incident or Return':'incident_or_return',
        'Primary Issue':'primary_issue',
        'Secondary Issue':'secondary_issue',
        'Comment':'comment',
        'Photos':'photos',
        'Image ID':'image_id',
        'Image for Incident or Return':'image_for_incident_or_return',
        'Image URL':'image_url',
        'Order Product ID':'order_product_id',
        'Parcel Type':'parcel_ype',
        'Return Count':'return_count',
        'Total Incidents Count':'total_incidents_count',
        'Lost Incidents Count':'lost_incidents_count',
        'Damage Incidents Count':'damage_incidents_count',
        'Defect Incidents Count':'defect_incidents_count',
        'Misinformation Incidents Count':'misinformation_incidents_count',
        'Mis-Shipped Incidents Count':'mis_shipped_incidents_count',
        'Missing Parts Incidents Count':'missing_parts_incidents_count',
        'Other Incidents Count':'other_incidents_count',
        'Total Deductions ':'total_deductions',
        'Total Deductions Currency':'total_deductions_currency',
        'Improvement Plan':'improvement_plan',
        'Improvement Plan Start Date':'improvement_plan_start_date',
        'Improvement Plan Comment':'improvement_plan_comment'
    }
    df.rename(columns=column_mapping, inplace=True)

    

    return df


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

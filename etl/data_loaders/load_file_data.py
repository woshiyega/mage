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
    object_name = 'customer_complaint_daily/Wayfair/Summary-data-2023-04-23-to-2024-10-23.csv'

    response = client.get_object(bucket_name, object_name)
    excel_file = BytesIO(response.read())

    df = pd.read_csv(excel_file, dtype=str, encoding='utf-8')
    
    column_mapping = {
        'Product ID':'product_id',
        'Wayfair SKU':'wayfair_sku',
        'Risk Level':'risk_level',
        'Incidents Number':'Incidents_number',
        'Incidents Adjusted Delivered Quantity':'Incidents_adjusted_delivered_quantity',
        'Incidents Rate':'Incidents_rate',
        'Returns Number':'returns_number',
        'Delivered Quantity':'delivered_quantity',
        'Returns Rate':'returns_rate',
        'Parcel Type':'parcel_type',
        'Class':'class',
        'Last Delivery Date Reported':'last_delivery_date_reported',
        'Improvement Plan Status':'Improvement_plan_status',
        'Improvement Date':'Improvement_date',
        'Total Deductions ':'total_deductions',
        'Total Deductions Currency':'total_deductions_currency',
        'Replacement Parts Count':'replacement_parts_count',
        'Replacement Parts Confirmed No Response Rate':'replacement_parts_confirmed_no_response_rate',
        'Replacement Parts Confirmed No Rate':'replacement_parts_confirmed_no_rate',
        'Replacement Parts Confirmed Yes Pending Shipment Rate':'replacement_parts_confirmed_yes_pending_shipment_rate',
        'Replacement Parts Cancellation Rate':'replacement_parts_cancellation_rate'
    }
    df.rename(columns=column_mapping, inplace=True)

    if 'last_delivery_date_reported' in df.columns:
        df['last_delivery_date_reported'] = pd.to_datetime(df['last_delivery_date_reported'], errors='coerce')
        df['last_delivery_date_reported'] = df['last_delivery_date_reported'].dt.strftime('%Y-%m-%d')

    return df


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

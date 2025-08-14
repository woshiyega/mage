if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

from clickhouse_driver import Client
import pandas as pd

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
def load_data(*args, **kwargs):
    """
    Template code for loading data from any source.

    Returns:
        Anything (e.g. data frame, dictionary, array, int, str, etc.)
    """
    # Specify your data loading logic here
    query = """
        CREATE VIEW IF NOT EXISTS rs_ads.msku_quantity_price_analysis_base_data
        (
            `sales_channel` String,
            `sale_platform` String,
            `shop_name` Nullable(String),
            `purchase_date_pst` Nullable(Date),
            `purchase_date_utc` Nullable(Date),
            `order_id` Nullable(String),
            `status` Nullable(String),
            `platform_status` Nullable(String),
            `msku` Nullable(String),
            `quantity_ordered` Nullable(Int32),
            `currency_code` Nullable(String),
            `item_price` Nullable(Decimal(38,8)),
            `net_sale` Nullable(Decimal(38,8)),
            `net_sale_wo_refund` Nullable(Decimal(38,8)),
            `net_user_pay` Nullable(Decimal(38,8)),
            `shipping_price` Nullable(Decimal(18,8)),
            `shipping_price_platform_discount` Decimal(38, 8),
            `w_shipping_price_platform_discount` Decimal(38,8),
            `shipping_price_seller_discount` Nullable(Decimal(18,8)),
            `platform_discount` Decimal(18,8),
            `refund` Nullable(Decimal(38,8)),
            `user_pay` Nullable(Decimal(38,8)),
            `tax` Nullable(Decimal(38,8)),
            `discount_fee` Nullable(Decimal(38,8)),
            `ratio` Nullable(Float64),
            `promotion_discount` Nullable(Decimal(18,8)),
            `MSKU` String,
            `platform` String,
            `shop` String,
            `site` String,
            `spu` String,
            `product_type` String,
            `products_id` String,
            `products_name` String,
            `project_leader` String,
            `products_org` String,
            `first_level_category_name` String,
            `secondary_category_name` String,
            `seasonal` String,
            `accessory_products` String
        ) AS
        SELECT
            a.*,
            b.*
        FROM
        (
            SELECT
                sales_channel,
                sale_platform,
                shop_name,
                toDate(purchase_date_pst) AS purchase_date_pst,
                toDate(purchase_date_utc) AS purchase_date_utc,
                order_id,
                status,
                platform_status,
                msku,
                quantity_ordered,
                currency_code,
                item_price,
                net_sale,
                net_sale_wo_refund,
                net_user_pay,
                shipping_price,
                shipping_price_platform_discount,
                w_shipping_price_platform_discount,
                shipping_price_seller_discount,
                platform_discount,
                refund,
                user_pay,
                tax,
                discount_fee,
                ratio,
                promotion_discount
            FROM rs_dw.sale_order_detail_msku_full AS sodf
        ) AS a
        LEFT JOIN
        (
            SELECT DISTINCT
                msku AS MSKU,
                platform,
                shop,
                site,
                spu,
                product_type,
                products_id,
                products_name,
                project_leader,
                products_org,
                first_level_category_name,
                secondary_category_name,
                seasonal,
                accessory_products
            FROM
            (
                SELECT
                    *,
                    row_number() OVER (PARTITION BY msku ORDER BY products_id DESC) AS rno
                FROM rs_dw.e_products_mapping
                FINAL
            ) AS tmp
            WHERE rno = 1
        ) AS b 
        ON (a.msku = b.MSKU) AND (lower(a.sale_platform) = lower(b.platform));
    """

    df = my_getdata_clickhouse(query)
    print('CREATE VIEW: ', query)

    query = """
        SELECT * FROM rs_ads.msku_quantity_price_analysis_base_data;
    """
    df_order_data = my_getdata_clickhouse(query)
    print('SELECT: ', query)
    df_order_data.columns = [
        'sales_channel'
        ,'sale_platform'
        ,'shop_name'
        ,'purchase_date_pst'
        ,'purchase_date_utc'
        ,'order_id'
        ,'status'
        ,'platform_status'
        ,'msku'
        ,'quantity_ordered'
        ,'currency_code'
        ,'item_price'
        ,'net_sale'
        ,'net_sale_wo_refund'
        ,'net_user_pay'
        ,'shipping_price'
        ,'shipping_price_platform_discount'
        ,'w_shipping_price_platform_discount'
        ,'shipping_price_seller_discount'
        ,'platform_discount'
        ,'refund'
        ,'user_pay'
        ,'tax'
        ,'discount_fee'
        ,'ratio'
        ,'promotion_discount'
        ,'MSKU'
        ,'platform'
        ,'shop'
        ,'site'
        ,'spu'
        ,'product_type'
        ,'products_id'
        ,'products_name'
        ,'project_leader'
        ,'products_org'
        ,'first_level_category_name'
        ,'secondary_category_name'
        ,'seasonal'
        ,'accessory_products']
    print('df_order_data: ', df_order_data.shape)
    print('df_order_data: ', df_order_data.head())
    
    return df_order_data


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

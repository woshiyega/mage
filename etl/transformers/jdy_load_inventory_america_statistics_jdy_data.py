if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from etl.utils.jdy_api_wrapper import load_entry_datalist
from datetime import datetime, timedelta

@transformer
def transform(data, data_2, *args, **kwargs):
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

    widgets_name = data_2[['widgetName', 'label']].set_index('widgetName').to_dict()['label']
    kwarg_logger = kwargs.get('logger')
    date_end = kwargs['execution_date'].strftime('%Y-%m-%d')
    today = datetime.now()
    date_seven_days_ago = today - timedelta(days=0)
    date_start = date_seven_days_ago.strftime('%Y-%m-%d')
    app_id, entry_id = data.iloc[0]['app_id'], data.iloc[0]['entry_id']
    data_o = load_entry_datalist(app_id, entry_id, date_start, date_end, kwargs['bearer'], kwarg_logger)
    if data_o is None:
        return {}
    data_o.rename(columns=widgets_name, inplace=True)
    data_o.rename(columns={'积加品名':'G product name',
                           '积加SKU':'G sku',
                           '款型':'style',
                           '一类目':'first category',
                           '二类目':'second category',
                           '单价':'price',
                           '海外仓可售库存':'Overseas Warehouse Available Stock',
                           '海外仓到仓未上架':'Overseas WH Received Not Shelved Yet',
                           '海外仓货柜在途库存':'Overseas Warehouse Container Inventory in Transit',
                           '海外仓二程调拨库存':'Secondary Leg Transfer Stock in Overseas WH',
                           'wayfair-CG仓可售库存':'Wayfair CG Warehouse Sellable Inventory',
                           'wayfair-CG仓不可售库存':'Wayfair CG Warehouse Non Sellable Inventory',
                           'wayfair-CG仓直发海运在途库存':'Wayfair CG Direct Ocean Shipment in Transit',
                           'wayfair-CG仓二程调拨在途库存':'Wayfair CG Secondary Transfer Inventory in Transit',
                           'FBA仓  可售库存':'FBA Fulfillable Inventory',
                           'FBA仓（海运）在途库存':'FBA Inbound Inventory Ocean Freight',
                           'FBA仓（二程调拨）在途库存':'FBA Transfer Inventory in Transit Replenishment',
                           '总可售库存':'Total sellable inventory',
                           '总在途库存(海运在途+二程调拨+到仓未上架+不可售）':'Total In Transit Exposure Ocean In Transit Secondary Transfer Received Not Shelved Non Sellable',
                           'RIA-到仓未上架':'RIA Warehouse Received Not Shelved Yet',
                           'MNR1到仓未上架':'MNR1 Received Not Shelved',
                           '4259库存':'WH_4259_Inventory',
                           '4259到仓未上架':'WH_4259 Received Not Shelved',
                           '4148库存':'WH_4148_Inventory',
                           '4148到仓未上架':'WH_4148 Received Not Shelved',
                           'HYTX17-到仓未上架':'HYTX17 Received Not Shelved',
                           'GA-1':'GA1',
                           'GA-1到仓未上架':'GA1 Received Not Shelved',
                           'USCA003到仓未上架':'USCA003 Received Not Shelved',
                           'ALLA1到仓未上架':'ALLA1 Received Not Shelved',
                           'CA-1375':'CA_1375',
                           'CA-1375到仓未上架':'CA_1375 Received Not Shelved',
                           'HYTX20到仓未上架':'HYTX20 Received Not Shelved',
                           'HYTX15到仓未上架':'HYTX15 Received Not Shelved',
                           'HYTX20-C':'HYTX20_C',
                           'HYTX20-C-到仓未上架':'HYTX20_C Received Not Shelved',
                           'Amerlife NJ到仓未上架':'Amerlife NJ Received Not Shelved',
                           'HYTX19到仓未上架':'HYTX19 Received Not Shelved',
                           '数据时间':'data_time'
                           }, inplace=True)
    data_o.columns = [c.replace(' ','_').replace('(','_').replace(')', '').lower() for c in data_o.columns]
    data_o['snapshot'] = (today - timedelta(days=2)).strftime('%Y-%m-%d')
    return data_o


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

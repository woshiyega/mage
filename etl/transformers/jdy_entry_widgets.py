import pandas as pd
import requests
import time
from etl.utils.jdy_api_wrapper import load_entry_widgets
if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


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
    kwarg_logger = kwargs.get('logger')
    results = []
    items = []
    for idx, row in data.iterrows():
        widget = load_entry_widgets(app_id=row['app_id'], entry_id=row['entry_id'], bearer=kwargs['bearer'], kwarg_logger=kwarg_logger)
        if widget is not None:
            widget['app_name'] = row['app_name']
            widget['entry_name'] = row['name']
            # 将非subform widgets直接添加到结果列表
            non_subform_widgets = widget[widget['type'] != 'subform'].copy()
            results.append(non_subform_widgets)
            subform_widgets = widget[widget['type'] == 'subform']
            for _, w in subform_widgets.iterrows():
                 if 'items' in w and isinstance(w['items'], list): 
                    subform_items_df = pd.DataFrame(w['items'])
                    if not subform_items_df.empty:
                        subform_items_df['parent_widget_name'] = w['name']
                        subform_items_df['app_id'] = w['app_id']
                        subform_items_df['entry_id'] = w['entry_id']
                        results.append(subform_items_df)
    if results:
        combined_data = pd.concat(results, axis=0, ignore_index=True)
        return combined_data

        


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

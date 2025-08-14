if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
import json
import pandas as pd
from etl.utils.qxzg_api_wrapper import PartExtractor
from datetime import datetime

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
    extractor = PartExtractor(app_key=kwargs.get('qxzg_api_key'), endpoint=kwargs.get('qxzg_api'))
    results = []
    kwarg_logger = kwargs.get('logger')
    
    for idx, row in data.iterrows():
        txt = row['accessories']
        if txt == 'nan':
            results.append(
                [row['order_id'], 0, txt, None, None, None, datetime.now(), datetime.now()]
            )
            continue

        try:
            kwarg_logger.info(f"处理: {txt}")
            extraction = extractor.Extract(part_info=txt).get('result')
            t = json.loads(extraction)
            for idx, pi in zip(range(len(t)), t):
                results.append(
                    [row['order_id'], idx, txt, pi['part'], pi['quantity'], pi['unit'], datetime.now(), datetime.now()]
                )
        except Exception as e:
            kwarg_logger.warn(f"{txt} -- 提取错误. {e}")
            continue

    data = pd.DataFrame(results, columns=['order_id', 'part_id', 'accessories', 'part', 'quantity', 'unit', 'create_time', 'update_time'])
    return data


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

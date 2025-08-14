if 'custom' not in globals():
    from mage_ai.data_preparation.decorators import custom
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
import pandas as pd


@custom
def transform_custom(*args, **kwargs):
    """
    args: The output from any upstream parent blocks (if applicable)

    Returns:
        Anything (e.g. data frame, dictionary, array, int, str, etc.)
    """
    # Specify your custom logic here
    #print(kwargs)
    payload = pd.DataFrame([{
        'pipeline_uuid': kwargs['pipeline_uuid'],
        'status': 'initial',
        'execution_date': kwargs['execution_date'],
        'event': kwargs['event'],
        'context': kwargs['context'],
    }])
    #payload.set_index('pipeline_uuid', inplace=True)
    return payload


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

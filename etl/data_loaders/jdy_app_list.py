import io
import pandas as pd
from etl.utils.jdy_api_wrapper import load_app_list
import requests
if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@data_loader
def load_data_from_api(*args, **kwargs):
    """
    Template for loading data from API
    """
    kwarg_logger = kwargs.get('logger')
    return load_app_list(bearer=kwargs.get('bearer'), kwarg_logger=kwarg_logger)


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

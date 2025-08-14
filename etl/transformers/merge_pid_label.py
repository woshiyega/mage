import pandas as pd 

if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@transformer
def transform(data, data_2, data_3, *args, **kwargs):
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
    df_itemid_label_rule_human_v2 = data
    df_spu_manager = data_2
    df_spu_status_human_data = data_3 

    df_itemid_label_rule_human = pd.merge(df_itemid_label_rule_human_v2, df_spu_manager, left_on='SPU', right_on='spu', how='left')
    df_itemid_label_rule_human = df_itemid_label_rule_human.drop(columns=['spu', 'cnt'])
    df_itemid_label_rule_human = pd.merge(df_itemid_label_rule_human, df_spu_status_human_data, on='SPU', how='left')
    df_itemid_label_rule_human['spu_status'] = df_itemid_label_rule_human.apply(lambda r: str(str('' if pd.isna(r['spu_status']) else r['spu_status'])), axis=1)
    
    print('df_itemid_label_rule_human: ', df_itemid_label_rule_human.shape)
    print('df_itemid_label_rule_human:\n ', df_itemid_label_rule_human.head())
    
    return df_itemid_label_rule_human


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

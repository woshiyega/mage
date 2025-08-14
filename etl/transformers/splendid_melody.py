if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from clickhouse_driver import Client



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
    source_config = {'host':'192.168.31.61', 'port':19000, 'user':'bi_owner', 'password':'bi@rsjc1234'}
    target_config = {'host':'192.168.31.57', 'port':9000, 'user':'user', 'password':'pass'}

    # 获取源表结构（文献1）
    source_client = Client(**source_config)
    ddl = source_client.execute("SELECT create_table_query FROM system.tables WHERE database='db' AND name='table'")[0][0]

    # 在目标库建表（文献5）
    target_client = Client(**target_config)
    target_client.execute(f"CREATE TABLE IF NOT EXISTS db.table {ddl}")

# 直接同步数据（文献1）
target_client.execute("""
INSERT INTO db.table 
SELECT * FROM remote('source_host:9000', 'db', 'table', 'user', 'pass')
""")
    return data


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

from deep_translator import GoogleTranslator
import time
if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
import pandas as pd
from deep_translator import GoogleTranslator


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
    return {}   # 暂停Google翻译

    proxies_local = {
    "https": "192.168.31.6:7890",
    "http": "192.168.31.6:7890"
    }
    # cache to reduce api call
    kwarg_logger = kwargs.get('logger')
    trans_cache = {}
    results = []
    #print(data.head())
    for idx, row in data.iterrows():
        title = row['title']#.decode('utf-8')
        content = row['content']#.decode('utf-8')
        cache_hit = False
        if row['review_id'] in trans_cache:
            title_trans = trans_cache[row['review_id']]['title']
            content_trans = trans_cache[row['review_id']]['content']
            cache_hit = True
        else:
            try:
                # print('title len:', len(title), 'content len:', len(content))
                if not title and not content:
                    translated = '#|#'
                else:
                    translated = GoogleTranslator(
                        source='auto', target='zh-CN', proxies=proxies_local).translate(
                            ' #|# '.join([title, content]))
                tmp = translated.split('#|#')
                title_trans = tmp[0].strip()
                content_trans = tmp[1].strip()
                trans_cache[row['review_id']] = { 'title': title_trans, 'content': content_trans }
                cache_hit = False
            except Exception as e:
                kwarg_logger.warn(f"{row['review_id']} -- 翻译错误，跳过")
                continue
        
        kwarg_logger.info(f"{row['review_id']} -- {title_trans}")
        results.append([row['platform'], row['id'], row['review_id'], row['uname'], title, content, title_trans, content_trans, row['star'], row['star_final'], row['review_date'], row['update_date']])
        
        if not cache_hit:
            time.sleep(3)
    results = pd.DataFrame(results, columns=['platform', 'id', 'review_id', 'uname', 'title', 'content', 'title_trans', 'content_trans', 'star', 'star_final', 'review_date', 'update_date'])
    return results


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

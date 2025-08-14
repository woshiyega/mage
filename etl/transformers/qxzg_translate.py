import pandas as pd
from etl.utils.qxzg_api_wrapper import ReviewTranslator
if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
import json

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
    trans_cache = {}
    results = []
    translator = ReviewTranslator(app_key=kwargs.get('qxzg_api_key'), endpoint=kwargs.get('qxzg_api'))
    #print(data.head())
    
    for idx, row in data.iterrows():
        title = row['title']
        content = row['content']
        product_name = row['product_name']
        # print('title', title, 'content', content, 'product_name', product_name)
        if row['review_id'] in trans_cache:
            title_trans = trans_cache[row['review_id']]['subject']
            content_trans = trans_cache[row['review_id']]['content']
        else:
            #print(row['review_id'], content)
            try:
                if (title is None or title == '') and (content is None or content == ''):
                    title_trans = ''
                    content_trans = ''
                else:
                    if product_name is not None and product_name != '':
                        context = product_name
                    elif row['category'] is not None and row['category'] != '':
                        context = row['category']
                    else:
                        context = 'unknown product'
                        
                    translation = translator.Translate(
                        subject='None' if title is None or title == '' else title, 
                        content='None' if content is None or content == '' else content, 
                        product=context).get('output')
                    t = json.loads(translation)
                    title_trans = t['subject'] if title is not None and title != '' else ''
                    content_trans = t['content'] if content is not None and content != '' else ''
                
                trans_cache[row['review_id']] = { 'subject':title_trans, 'content': content_trans }
            except Exception as e:
                kwarg_logger.warn(f"{row['review_id']} -- 翻译错误，跳过. {e}")
                continue
        
        kwarg_logger.info(f"{row['review_id']} -- {title_trans}")
        results.append([row['platform'], row['id'], row['review_id'], row['category'], row['category_name'], row['asin'], row['listing_name'], row['product'], row['product_name'], row['uname'], title, content, title_trans, content_trans, row['star'], row['star_final'], row['review_date'], row['update_date']])
        #break
        
        
    results = pd.DataFrame(results, columns=['platform', 'id', 'review_id', 'category', 'category_name', 'asin', 'listing_name', 'product', 'product_name', 'uname', 'title', 'content', 'title_trans', 'content_trans', 'star', 'star_final', 'review_date', 'update_date'])
    return results


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

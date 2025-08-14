if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from etl.utils.qxzg_api_wrapper import ReviewTranslator
import pandas as pd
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
        title = row['subject']#.decode('utf-8')
        content = row['content']#.decode('utf-8')
        product_name = row['product_name']
        if row['ticket_number'] in trans_cache:
            title_trans = trans_cache[row['ticket_number']]['subject']
            content_trans = trans_cache[row['ticket_number']]['content']
        else:
            #print(row['review_id'], content)
            try:
                # print(title)
                # print(content)
                # print(product_name)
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
                
                trans_cache[row['ticket_number']] = { 'subject':title_trans, 'content': content_trans }

            except Exception as e:
                kwarg_logger.warn(f"{row['ticket_number']} -- 翻译错误，跳过. {e}")
                continue
        
        kwarg_logger.info(f"{row['ticket_number']} -- {title_trans}")
        results.append([row['platform_code'], row['ticket_number'],row['id'],row['origin_shop_id'],row['update_time'],row['ticket_session_id'],row['category_code'], row['asin'],row['msku'],row['product_name'], title, content, title_trans, content_trans,row['create_time']])
        #break
        
    results = pd.DataFrame(results, columns=['platform_code', 'ticket_number', 'id','origin_shop_id','update_time','ticket_session_id','category_code','asin', 'msku','product_name','title', 'content', 'title_trans', 'content_trans', 'create_time'])
    return results


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

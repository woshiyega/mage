if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
from etl.utils.minio_wrapper import download_image
import json
import pandas as pd
import os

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
    logger = kwargs.get('logger')

    results = []
    for idx, row in data.iterrows():
        media_json = json.loads(row['media'])
        instance_ok = True
        review_imgs = []
        review_vids = []
        for t, k in zip([0, 1], ['reviewImageUrls', 'videos']):
            if t==0: # 处理图像，不处理视频
                for idx, src_url in zip(range(len(media_json[k])), media_json[k]):
                    logger.info(f'fetch: {src_url}')
                    thumbnail_path = 'thumbnail/'+os.path.basename(src_url)
                    status_thumbnail = download_image(src_url, thumbnail_path)
                    img_url = src_url.replace('_SY88', '_SL1600_')
                    logger.info(f'fetch: {img_url}')
                    storage_path = 'images/'+os.path.basename(img_url)
                    status_img = download_image(img_url, storage_path)
                    if status_thumbnail and status_img:
                        review_imgs.append([src_url, t, thumbnail_path, storage_path, idx])
                    instance_ok = instance_ok and status_thumbnail and status_img
                    #print(review_imgs)
            elif t==1: # 处理视频，只下载视频封面
                for idx, vid in zip(range(len(media_json[k])), media_json[k]):
                    vid_img = vid['videoSlateImgUrl']
                    vid_url = vid['videoUrl']
                    thumbnail_v_path = 'thumbnail/'+os.path.basename(vid_img)
                    status_vid_thumbnail = download_image(vid_img, thumbnail_v_path)
                    if status_vid_thumbnail:
                        review_vids.append([vid_url, t, thumbnail_v_path, None, idx])
                    instance_ok = instance_ok and status_vid_thumbnail
        
        if instance_ok:
            for review_img in review_imgs+review_vids:
                results.append([
                    'AMAZON',
                    row['review_id'],
                    review_img[4],
                    row['category'],
                    row['category_name'],
                    row['asin'],
                    row['product'],
                    row['product_name'],
                    review_img[0],
                    review_img[1],
                    review_img[2],
                    review_img[3],
                    row['star'],
                    row['star_final'],
                    row['review_date'],
                    row['update_date']
                ]
                )
    results = pd.DataFrame(data=results, columns=[
        'platform', 'review_id', 'media_id', 'category', 'category_name', 'asin', 'product',
        'product_name', 'media_url', 'media_type', 'thumbnail', 'path', 'star',
        'star_final', 'review_date', 'update_date'])
    return results


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'

from minio import Minio
from minio.error import S3Error
import io
import requests

proxies_local = {
    "https": "192.168.31.6:7890",
    "http": "192.168.31.6:7890"
}

client = Minio(endpoint="192.168.31.66:60005", access_key="8hKoHFJY1yASAd62a4r2", secret_key="J0K3XXTDThHgFuC0nId7YpCKY809CqMPct0BeVnd", secure=False)


def download_image(url: str, object_name:str, bucket_name: str='crm')->str:
    response = requests.get(url) #, proxies=proxies_local)
    if response.status_code == 200:
        mime_type = 'image/jpeg' if '.jpg' in object_name else 'image/png' if '.png' in object_name else 'image/gif' if '.gif' in object_name else 'image/webp' if '.webp' in object_name else 'image/bmp'
        try:
            client.put_object(
                bucket_name, 
                object_name,
                data=io.BytesIO(response.content),
                length=len(response.content),
                content_type= mime_type
            )
            return True
        except S3Error as err:
            print(f"上传图片失败:{err}")
            return False
    else:
        print(f"无法下载图片，状态码：{response.status_code}")
        return False
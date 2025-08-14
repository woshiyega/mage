import requests
import logging


class QxzgApiBase:
    def __init__(self, app_key: str='app-chIKC3bQCDB5ZGeVFqyWl8NB', endpoint: str='http://192.168.31.6/zg-plat/v1/workflows/run'):
        self.endpoint = endpoint
        self.app_key = app_key
        self.auth_header = { 'Authorization': f'Bearer {app_key}' }

    def make_api_call(self, inputs):
        resb = requests.post(
            self.endpoint,
            headers=self.auth_header,
            json = inputs)
        if resb.status_code == 200:
            return resb.json()
        else:
            logging.warn(f'http status code: {resb.status_code}')
            return resb
    
class QxzgTranslator(QxzgApiBase):
    def Translate(self, text, product, output_lan='cn'):
        resb = self.make_api_call(
            inputs= {
            'inputs': {
                'input': text,
                'product': product,
            },
            'response_mode': 'blocking',
            'user': 'ruisi'
        })
        if resb:
            return resb['data']['outputs']#['modify_en']

class ReviewTranslator(QxzgApiBase):
    def Translate(self, subject, content, product, output_lan='cn'):
        resb = self.make_api_call(
            inputs= {
            'inputs': {
                'subject': subject,
                'content': content,
                'product': product,
            },
            'response_mode': 'blocking',
            'user': 'ruisi'
        })
        if resb:
            return resb['data']['outputs']#['modify_en']

class PartExtractor(QxzgApiBase):
    def Extract(self, part_info):
        resb = self.make_api_call(
            inputs= {
            'inputs': {
                'part_info': part_info,
            },
            'response_mode': 'blocking',
            'user': 'ruisi'
        })
        if resb:
            return resb['data']['outputs']#['modify_en']
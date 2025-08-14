import pandas as pd
import requests
import json


def load_app_list(bearer: str, kwarg_logger = None) -> pd.DataFrame:
    url = 'https://api.jiandaoyun.com/api/v5/app/list'
    headers = {
        "Authorization": bearer,
        "Content-Type": "application/json"
    }
    response = requests.post(url, headers=headers)
    if response.status_code == 200:
        response_data = response.json()
        data = pd.DataFrame(response_data['apps'])
        return data
    else:
        return None


def load_entry_list(app_id: str, bearer: str, kwarg_logger = None) -> pd.DataFrame:
    url = f'https://api.jiandaoyun.com/api/v5/app/entry/list'
    headers = {
        "Authorization": bearer,
    }
    payload = {  
        'app_id': app_id,
        'skip':0,
        'limit':0
    }
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        response_data = response.json()
        data = pd.DataFrame(response_data['forms'])
        kwarg_logger.info(f'Load app entry: {app_id}')
        return data
    else:
        kwarg_logger.warn(f'Error load entry. {response.status_code}')
        return None

def  load_entry_widgets(app_id: str, entry_id: str, bearer: str, kwarg_logger = None):
    url = f'https://api.jiandaoyun.com/api/v5/app/entry/widget/list'
    headers = {
        "Authorization": bearer,
    }
    payload = {  
        "app_id": app_id,
        "entry_id": entry_id
    }
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        response_data = response.json()
        d = pd.DataFrame(response_data['widgets'])
        d['entry_id'] = entry_id
        d['app_id'] = app_id
        kwarg_logger.info(f'Load entry widgets: {entry_id}')
        return d
    else:
        kwarg_logger.warn(f'Error load entry widgets. {response.status_code}')
        return None



def load_entry_datalist(app_id: str, entry_id: str, date_start: str, date_end: str, bearer: str, kwarg_logger = None, run_limit: int=-1, limit: int=100) -> pd.DataFrame:
    data_o = None
    data_id = ''
    url = f'https://api.jiandaoyun.com/api/v5/app/entry/data/list'
    headers = {
            "Authorization": bearer,
            "Content-Type": "application/json"
        }

    done = False
    first_run = True
    cnt = 0
    while not done:
        payload = {  
            "app_id": app_id,
            "entry_id": entry_id,
            "data_id": data_id,
            "limit": limit,
            "filter": {
                "rel": "and",
                "cond": [
                    {
                        "field": "updateTime",
                        "type": "datetime",
                        "method": "range",
                        "value": [date_start, date_end]
                    }
                ]
            }
        }
        with requests.Session() as session:
            response = session.post(url, headers=headers, json=payload) # data=json.dumps(payload)) # 
            if response.status_code == 200:
                response_data = response.json()
                d = pd.DataFrame(response_data['data'])
                if d.empty:
                    done = True
                    continue
                d['creator'] = d['creator'].apply(lambda x:x['name'] if x else None)
                d['updater'] = d['updater'].apply(lambda x:x['name'] if x else None)
                d['deleter'] = d['deleter'].apply(lambda x:x['name'] if x else None)
                if len(d) == limit: # 返回长度小于最大长度时结束循环
                    data_id = d['_id'].iloc[-1]
                    done = False
                    if kwarg_logger is not None:
                        kwarg_logger.info(f'Round-{cnt}: Loading {len(d)} records. next entry {data_id}')
                else:
                    done = True
                    if kwarg_logger is not None:
                        kwarg_logger.info(f'Round-{cnt}: Loading {len(d)} records. Done')
                if first_run:
                    data_o = d
                    first_run = False
                else:
                    data_o = pd.concat([data_o, d], axis=0)
                #results.append(d)
                cnt += 1
                if cnt> run_limit and run_limit>0: 
                    done = True
            else:
                if kwarg_logger is not None:
                    kwarg_logger.warning(f"Failed with status code: {response.status_code}, {response.json()}") 
    #data = pd.concat(results, axis=0)
    return data_o
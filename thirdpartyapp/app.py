import requests
import json

URL = 'http://127.0.0.1:8000/companyes/'
def get_data_from_api(id = None):
    data = {}
    if id is not None:
        data = {'id': id}
    json_data = json.dumps(data)
    req = requests.get(url=URL, data=json_data)
    data = req.json()
    print(data)
    
# get_data_from_api(1) 

def post_data_to_api():
    data = {
        'name':'Test Company',
        'address':'Test Address',
        'company_type':'IT',
    }
    json_data = json.dumps(data)   
    req = requests.post(url=URL, data=json_data)
    data = req.json()
    print(data)
    
# post_data_to_api() 

def update_data_to_api(id):
    data = {
        'id': id,
        'name':'Updated Company',
        'address':'Updated Address',
        # 'company_type':'IT',
    }  
    
    json_data = json.dumps(data)
    req = requests.put(url=URL, data=json_data)
    data = req.json()
    print(data)  
    
    
update_data_to_api(2)    
import json
import requests
import pandas as pd

def get_users():
    url = "https://quanlythuocv1.vss.gov.vn/api/scopes/user"
    headers = {
        "Authorization": "QQvUXmS7cMfpWzJ6",
        "Content-Type": "application/json"
    }
    response = requests.post(url, headers=headers)
    data = response.json()
    totalpage = data['totalPage']
    results = data['data']
    return results

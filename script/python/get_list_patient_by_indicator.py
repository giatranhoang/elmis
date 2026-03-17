import json
import requests
import pandas as pd

def get_patient_by_indicator(mact, row_ma_cskcb, kytk):
    url = "https://quanlythuocv1.vss.gov.vn/api/chiso/lstBNCanhBao"
    params = {
        "kyTK": kytk,
        "maCt": mact,
        "maCs" : row_ma_cskcb['siteId']
    }
    headers = {
        "Authorization": "YVZeHBIlLyavjhhA",
        "Content-Type": "application/json"
    }
    response = requests.post(url, json=params, headers=headers)
    try:
        data = response.json()
        list_patient = data['data']
    except Exception as e:
        # print(f"Error decoding JSON for siteId {params['ma_cskcb']}: {e}")
        list_patient = None
    kytk_cs = kytk
    mact_cs = mact
    return pd.DataFrame(list_patient)

if __name__ == "__main__":
    row = pd.Series({ "siteId": '79582'})
    df = pd.DataFrame(get_patient_by_indicator('W02', row, '202503'))
    print(df)
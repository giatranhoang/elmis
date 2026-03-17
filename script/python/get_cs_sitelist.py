# This file is to transform list of indicators and sites of EpiC

import json
import requests
import pandas as pd

# EpiC Site List
data = {
    'siteName': [
        'Toàn Quốc',
        'TTYT Quận 3',
        'TTYT Quận 6',
        'TTYT Quận 8',
        'TTYT Quận 11',
        'TTYT Thủ Đức- KV 2',
        'TTYT Thủ Đức- KV 3',
        'TTYT Nhà Bè',
        'TTYT Hóc Môn',
        'TTYT Bình Thạnh',
        'BV TP Thủ Đức',
        'TTYT Khu vực Long Khánh',
        'Phòng khám chuyên khoa HIV/AIDS thuộc CDC Đồng Nai',
        'Trung Tâm Y Tế Tp. Biên Hoà',
        'Bệnh viện Da liễu Đồng Nai',
        'Trung Tâm Y Tế Long Thành',
        'Phòng khám đa khoa thuộc TTYT khu vực Long Khánh',
        'Bệnh viện Đa Khoa Tây Ninh',
        'Trung tâm y tế Thị xã Hòa Thành',
        'Trung tâm y tế Thị xã Trảng Bàng',
        'Trung tâm y tế Gò Dầu',
        'Trung tâm y tế Bến Cầu',
        'Bệnh viện Việt Nam - Thụy Điển Uông Bí',
        'Bệnh viện Đa khoa tỉnh Quảng Ninh',
        'Bệnh viện Đa khoa Cẩm Phả',
        'Bệnh viện Đa khoa Khu vực Cẩm Phả',
        'Trung tâm Y tế thị xã Quảng Yên',
        'Trung tâm Y tế huyện Tiên Yên',
        'Bệnh viện Đa khoa Hạ Long',
        'Trung tâm Y tế huyện Vân Đồn',
        'Trung tâm Y tế thành phố Đông Triều',
        'Trung tâm Y tế thành phố Hạ Long',
        'Trung tâm Y tế thành phố Móng Cái',
        'Khoa Phòng chống HIV/AIDS, Trung tâm KSBT Tiền Giang',
        'BVĐK Khu vực Gò Công',
        'BVĐK Khu vực Cai Lậy', 
        'BVĐK Đồng Tháp',
        'BVĐK Sa Đéc',
        'BVĐKKV Hồng Ngự',
        'TTYT Khu vực Lấp Vò',
        'TTYT Khu vực Tháp Mười',
        'TTYT Khu vực Tam Nông',
        'TTYT Khu vực Thanh Bình',
        'BVĐK Bình Phước',
        'TTYT Khu vực Chơn Thành',
        'TTYT Khu vực Phước Long'],
    'siteId': [
        '',
        '79600',
        '79657',
        '79582',
        '79594',
        '79583',
        '79607',
        '79729',
        '79609',
        '79655',
        '79037',
        '75303',
        '75308',
        '75003',
        '75234',
        '75299',
        '75473',
        '72010',
        '72002',
        '72004',
        '72003',
        '72005',
        '22030',
        '22001',
        '22007',
        '22095',
        '22017',
        '22022',
        '22020',
        '22021',
        '22015',
        '22031',
        '22027',
        '82215',
        '82002',
        '82003',
        '87012',
        '87014',
        '87015',
        '87005',
        '87128',
        '87004',
        '87010',
        '70001',
        '70008',
        '70072'],
    'userName': [
        '',
        '79600_BV',
        '79657_BV',
        '79582_BV',
        '79594_BV',
        '79583_BV',
        '79607_BV',
        '79729_BV',
        '79609_BV',
        '79655_BV',
        '79037_BV',
        '75303_BV',
        '75308_BV',
        '75003_BV',
        '75234_BV',
        '75299_BV',
        '75473_BV',
        '72010_BV',
        '72002_BV',
        '72004_BV',
        '72003_BV',
        '72005_BV',
        '22030_BV',
        '22001_BV',
        '22007_BV',
        '22095_BV',
        '22017_BV',
        '22022_BV',
        '22020_BV',
        '22021_BV',
        '22015_BV',
        '22031_BV',
        '22027_BV',
        '82215_BV',
        '82002_BV',
        '82003_BV',
        '87012_BV',
        '87014_BV',
        '87015_BV',
        '87005_BV',
        '87128_BV',
        '87004_BV',
        '87010_BV',
        '70001_BV',
        '70008_BV',
        '70072_BV']
}

data['province'] = []

for item in data['siteId']:
    match item:
        case str() if "79" == item[:2]:
            data['province'].append('HCM')
        case str() if "72" == item[:2]:
            data['province'].append('TN')
        case str() if "75" == item[:2]:
            data['province'].append('ĐN')
        case str() if "22" == item[:2]:
            data['province'].append('QN')
        case str() if "82" == item[:2]:
            data['province'].append('TG')
        case str() if "87" == item[:2]:
            data['province'].append('DT')
        case str() if "70" == item[:2]:
            data['province'].append('BP')
        case "" :
            data['province'].append('Toàn quốc')
        case _:
            data['province'].append('Unknown')
    

def try_login(row):
    url = "https://quanlythuocv1.vss.gov.vn/api/auth/login"
    params = {
        "username": row['userName'],
        "password": "elmis@2025"
    }
    response = requests.post(url, json=params)
    trang_thai = response.json()
    thongdiep = ''
    access_key = ''
    fullname = ''
    if trang_thai['status'] == 0:
        thongdiep = trang_thai['mess']
    else:
        access_key = trang_thai['user']['access_token']
        fullname = trang_thai['user']['fullname']
    return pd.Series({
        'fullname': fullname,
        'daDangnhap': trang_thai['status'],
        'lyDo': thongdiep,
        'access_key': access_key})

def get_login_status():
    df_login_status = pd.DataFrame(data)
    df_login_status[['fullname', 'status', 'lyDo', 'access_key']] = df_login_status.apply(try_login, axis=1)
    return df_login_status

def get_indicators():
    with open('data\danhmuc\list_indicator.json', 'r') as file:
        indicators = json.load(file)
    indicators['data']
    target_indcators = pd.DataFrame(indicators['data'])
    return target_indcators[['arv_code', 'arv_title']]

def get_indicator_value(mact, kytk, row_ma_cskcb):
    url = "https://quanlythuocv1.vss.gov.vn/api/chiso/getValue"
    params = {
        "kyTK": kytk,
        "maCt": mact,
        "ma_cskcb" : row_ma_cskcb['siteId']
    }
    headers = {
        "Authorization": "QQvUXmS7cMfpWzJ6",
        "Content-Type": "application/json"
    }
    response = requests.post(url, json=params, headers=headers)
    try:
        data = response.json()
        if isinstance(data, dict) and 'value' in data:
            value_cs = data['value']
        else:
            value_cs = None  # or data if you want to keep the raw response
    except Exception as e:
        # print(f"Error decoding JSON for siteId {params['ma_cskcb']}: {e}")
        value_cs = None
    kytk_cs = kytk
    mact_cs = mact
    print(f"Result of {params['ma_cskcb']} in {kytk_cs} for {mact_cs}: {value_cs}")
    return pd.Series({
        'maCt': mact_cs,
        'kyTK': kytk_cs,
        'value': value_cs
    })

row = pd.Series({ "siteId": '75473'})
print(get_indicator_value("G26", "202510", row))

# row = pd.Series({ "userName": '79600_BS'})
# print(try_login(row))



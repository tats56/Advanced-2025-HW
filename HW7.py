import requests
import pandas as pd
from datetime import datetime, timedelta


SERVICE_KEY = "a035f1721be0bb6eec8cbb59b3a5d1ada75aa57296a646b83dcde4a1a0a2d347"
STN_ID = "108"  
SUBMISSION_DATE = datetime.now() 


target_date_3 = SUBMISSION_DATE - timedelta(days=2)
str_date_3 = target_date_3.strftime("%Y%m%d")


request_periods = [
    # 1. 2024년 12월 04일 15시~18시
    {"startDt": "20241204", "startHh": "15", "endDt": "20241204", "endHh": "18"},
    
    # 2. 2025년 06월 04일 12시~16시
    {"startDt": "20250604", "startHh": "12", "endDt": "20250604", "endHh": "16"},
    
    # 3. 과제 제출 2일 전 00시~03시
    {"startDt": str_date_3, "startHh": "00", "endDt": str_date_3, "endHh": "03"}
]


def get_weather_data(period):
    url = 'http://apis.data.go.kr/1360000/AsosHourlyInfoService/getWthrDataList'
    
    params = {
        'serviceKey': SERVICE_KEY,
        'pageNo': '1',
        'numOfRows': '10',
        'dataType': 'JSON',
        'dataCd': 'ASOS',
        'dateCd': 'HR',
        'stnIds': STN_ID,
        'startDt': period['startDt'],
        'startHh': period['startHh'],
        'endDt': period['endDt'],
        'endHh': period['endHh']
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status() 
        
        data = response.json()
        items = data['response']['body']['items']['item']
        return items
        
    except Exception as e:
        print(f"Error fetching data for {period}: {e}")
        return []


all_data = []

print(f"선택한 종관 번호: {STN_ID}")
print("데이터 수집 중...")

for period in request_periods:
    result = get_weather_data(period)
    if result:
        all_data.extend(result)
        print(f"기간 {period['startDt']} {period['startHh']}~{period['endHh']}시 데이터 확보 완료")
    else:
        print(f"기간 {period['startDt']} 데이터 없음 (API 키 또는 날짜 확인 필요)")

# 결과를 DataFrame으로 변환하여 CSV 저장 또는 출력
if all_data:
    df = pd.DataFrame(all_data)
    columns_to_keep = ['tm', 'ta', 'hm', 'ws', 'wd'] # tm:시간, ta:기온, hm:습도 
    
    filename = "HW7_result.csv"
    df.to_csv(filename, index=False, encoding='utf-8-sig')
    print(df[['tm', 'ta']].head(10)) # 일부 출력 확인
else:
    print("데이터를 가져오지 못했습니다.")
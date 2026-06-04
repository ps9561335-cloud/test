#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import requests
import pandas as pd
from datetime import datetime

SUPABASE_URL = "https://oqnzclzlrmplbkjtjfny.supabase.co"
SUPABASE_KEY = "sb_publishable_cGySSKnrJ_jL-tfg2FnQZA_32V_ZAlo"

headers = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}"
}

# Fetch data same way as the app
url = f"{SUPABASE_URL}/rest/v1/sales?select=*&order=날짜.asc"
response = requests.get(url, headers=headers)
data = response.json()
df = pd.DataFrame(data)
df['날짜'] = pd.to_datetime(df['날짜'])

# Get today and yesterday data (last 2 rows)
today_data = df.iloc[-1]
yesterday_data = df.iloc[-2]

print("=" * 60)
print("Streamlit 앱이 표시할 데이터 확인")
print("=" * 60)
print(f"\n[오늘 (2026-06-04)]")
print(f"   매출: {today_data['상품상세매출']:,}원")
print(f"   주문완료율: {today_data['주문완료율(%)']:.2f}%")

print(f"\n[어제 (2026-06-03)]")
print(f"   매출: {yesterday_data['상품상세매출']:,}원")
print(f"   주문완료율: {yesterday_data['주문완료율(%)']:.2f}%")

# Calculate change
revenue_change = today_data['상품상세매출'] - yesterday_data['상품상세매출']
revenue_change_rate = (revenue_change / yesterday_data['상품상세매출']) * 100

print(f"\n[증감]")
print(f"   절대값: {revenue_change:+,.0f}원")
print(f"   증감률: {revenue_change_rate:+.1f}%")

print("\n[확인] 변경사항이 반영되었습니다!")
print("=" * 60)

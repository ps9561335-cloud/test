#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import requests
import json

headers = {
    "apikey": "sb_publishable_cGySSKnrJ_jL-tfg2FnQZA_32V_ZAlo",
    "Authorization": "Bearer sb_publishable_cGySSKnrJ_jL-tfg2FnQZA_32V_ZAlo"
}

# Get latest 3 records
url = "https://oqnzclzlrmplbkjtjfny.supabase.co/rest/v1/sales?select=*&order=날짜.desc&limit=3"
response = requests.get(url, headers=headers)
data = response.json()

print("========== 최근 3개 레코드 ==========")
for record in data:
    날짜 = record['날짜']
    매출 = record['상품상세매출']
    print(f"날짜: {날짜}, 매출: {매출:,} (변경됨: 15000000)")
    print()

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import requests

st.set_page_config(page_title='홈앤쇼핑 상품상세 매출현황', layout='wide')

SUPABASE_URL = st.secrets["supabase"]["url"]
SUPABASE_KEY = st.secrets["supabase"]["key"]
TABLE_NAME = st.secrets.get("supabase", {}).get("table_name", "sales")

st.markdown("""
<style>
* {
    font-family: 'Malgun Gothic', sans-serif;
}

body {
    font-family: 'Malgun Gothic', sans-serif;
}

.metric-card {
    background-color: #F8F9FA;
    padding: 20px;
    border-radius: 8px;
    border: 1px solid #E0E3E8;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}"
    }
    url = f"{SUPABASE_URL}/rest/v1/{TABLE_NAME}?select=*&order=날짜.asc"
    response = requests.get(url, headers=headers)
    data = response.json()
    df = pd.DataFrame(data)
    df['날짜'] = pd.to_datetime(df['날짜'])
    return df

df = load_data()

today = df.iloc[-1]['날짜'].date()
yesterday = df.iloc[-2]['날짜'].date()

today_completion_rate = df.iloc[-1]['주문완료율(%)']
yesterday_completion_rate = df.iloc[-2]['주문완료율(%)']
today_revenue = df.iloc[-1]['상품상세매출']
yesterday_revenue = df.iloc[-2]['상품상세매출']
revenue_change = today_revenue - yesterday_revenue
revenue_change_rate = (revenue_change / yesterday_revenue) * 100

st.title('홈앤쇼핑 상품상세 매출현황')

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        '오늘 주문완료율',
        f'{today_completion_rate:.2f}%',
        delta=f'{today_completion_rate - yesterday_completion_rate:.2f}%'
    )

with col2:
    st.metric(
        '어제 주문완료율',
        f'{yesterday_completion_rate:.2f}%'
    )

with col3:
    st.metric(
        '오늘 매출',
        f'₩{today_revenue:,.0f}'
    )

with col4:
    st.metric(
        '어제 매출',
        f'₩{yesterday_revenue:,.0f}'
    )

with col5:
    st.metric(
        '어제 대비 증감률',
        f'{revenue_change_rate:+.1f}%',
        delta=f'₩{revenue_change:+,.0f}'
    )

st.markdown('---')

col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.subheader('일별 주문완료율 추이')

    fig_line = go.Figure()
    fig_line.add_trace(go.Scatter(
        x=df['날짜'],
        y=df['주문완료율(%)'],
        mode='lines+markers',
        name='주문완료율',
        line=dict(color='#4A90D9', width=2),
        marker=dict(size=5),
        hovertemplate='<b>%{x|%Y-%m-%d}</b><br>주문완료율: %{y:.2f}%<extra></extra>'
    ))

    fig_line.update_layout(
        font_family='Malgun Gothic',
        height=400,
        hovermode='x unified',
        plot_bgcolor='#FFFFFF',
        paper_bgcolor='#FFFFFF',
        xaxis_title='날짜',
        yaxis_title='주문완료율 (%)',
        xaxis=dict(showgrid=True, gridcolor='#E0E3E8'),
        yaxis=dict(showgrid=True, gridcolor='#E0E3E8'),
    )

    st.plotly_chart(fig_line, use_container_width=True)

with col_chart2:
    st.subheader('최근 30일 요일별 매출 비중')

    df_recent = df.tail(30).copy()
    df_recent['요일번호'] = df_recent['날짜'].dt.dayofweek
    df_recent['요일'] = df_recent['날짜'].dt.day_name()

    weekday_names = {
        0: '월요일',
        1: '화요일',
        2: '수요일',
        3: '목요일',
        4: '금요일',
        5: '토요일',
        6: '일요일'
    }

    df_recent['요일_ko'] = df_recent['요일번호'].map(weekday_names)

    revenue_by_weekday = df_recent.groupby('요일_ko')['상품상세매출'].sum().reset_index()
    revenue_by_weekday['요일순'] = revenue_by_weekday['요일_ko'].map({
        '월요일': 0,
        '화요일': 1,
        '수요일': 2,
        '목요일': 3,
        '금요일': 4,
        '토요일': 5,
        '일요일': 6
    })
    revenue_by_weekday = revenue_by_weekday.sort_values('요일순')

    colors = ['#2C5F8A', '#3A7BC8', '#4A90D9', '#5BA5E8', '#6EB5F2', '#7FC4F8', '#90D9FF']

    fig_pie = go.Figure()
    fig_pie.add_trace(go.Pie(
        labels=revenue_by_weekday['요일_ko'],
        values=revenue_by_weekday['상품상세매출'],
        marker=dict(colors=colors),
        hovertemplate='<b>%{label}</b><br>매출: ₩%{customdata:,.0f}<br>비중: %{percent}<extra></extra>',
        customdata=revenue_by_weekday['상품상세매출'],
        textposition='inside',
        textinfo='percent+label'
    ))

    fig_pie.update_layout(
        font_family='Malgun Gothic',
        height=400,
        paper_bgcolor='#FFFFFF',
    )

    st.plotly_chart(fig_pie, use_container_width=True)

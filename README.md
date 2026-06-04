# 홈앤쇼핑 상품상세 매출현황 대시보드

실시간 매출 데이터를 시각화하는 Streamlit + Supabase 기반 대시보드입니다.

## 🎯 주요 기능

- **실시간 매출 현황**: Supabase에서 최신 데이터 자동 조회
- **일별 추이 분석**: 주문완료율 변화 추적
- **요일별 분석**: 최근 30일 요일별 매출 비중
- **어제 대비 비교**: 증감액 및 증감률 표시

## 🏗️ 기술 스택

```
Frontend: Streamlit
Backend: Supabase PostgreSQL
Visualization: Plotly
Data Processing: Pandas
```

## 📦 프로젝트 구조

```
hns/
├── app.py                  # 메인 애플리케이션
├── SETUP_GUIDE.md         # 상세 설정 가이드
├── QUICKSTART.md          # 빠른 시작
├── .streamlit/
│   └── secrets.toml       # Supabase 설정 (보안)
├── .env.example           # 환경변수 템플릿
├── .mcp.json             # MCP 설정
├── data/
│   └── sales.csv         # 원본 데이터
└── scripts/
    ├── check_data.py     # 데이터 확인
    └── verify_app_data.py # 데이터 검증
```

## ⚡ 빠른 시작

### 1단계: 의존성 설치
```bash
pip install streamlit pandas plotly requests
```

### 2단계: Supabase 설정
`C:\hns\.streamlit\secrets.toml` 파일 생성:
```toml
[supabase]
url = "YOUR_SUPABASE_URL"
key = "YOUR_SUPABASE_KEY"
table_name = "sales"
```

### 3단계: 앱 실행
```bash
streamlit run app.py
```

자세한 설정은 [SETUP_GUIDE.md](./SETUP_GUIDE.md) 참고

## 📊 화면 구성

### 상단 메트릭
- 📈 오늘 주문완료율
- 📉 어제 주문완료율
- 💰 오늘 매출
- 💵 어제 매출
- 📊 어제 대비 증감률

### 차트
- **라인 차트**: 일별 주문완료율 추이
- **파이 차트**: 요일별 매출 분포

## 🔄 데이터 흐름

```
Supabase Database
       ↓
REST API (requests)
       ↓
Pandas DataFrame
       ↓
Plotly Visualization
       ↓
Streamlit Dashboard
```

## 🔐 보안

- Supabase API 키는 `.streamlit/secrets.toml`에 로컬 저장
- GitHub에는 업로드 안 함 (`.gitignore` 등록)
- 공개 API Key 사용 (publishable key)

## 📝 데이터베이스 스키마

### sales 테이블
```sql
- id: BIGSERIAL (기본키)
- 날짜: DATE (UNIQUE)
- 상품상세진입PV: BIGINT
- 주문서진입PV: BIGINT
- 주문완료PV: BIGINT
- 상품상세매출: BIGINT
- 주문완료율(%): NUMERIC
- created_at: TIMESTAMP
```

## 🛠️ 개발

### 데이터 확인
```bash
python verify_app_data.py
```

### Supabase 쿼리
```sql
-- 최근 데이터 조회
SELECT * FROM sales 
ORDER BY 날짜 DESC 
LIMIT 10;

-- 데이터 수정
UPDATE sales SET 상품상세매출 = 15000000 
WHERE 날짜 = '2026-06-04';
```

## 📚 유용한 링크

- [Streamlit 공식 문서](https://docs.streamlit.io)
- [Supabase 공식 문서](https://supabase.com/docs)
- [Plotly 시각화 가이드](https://plotly.com/python)

## 🚀 배포

### Streamlit Cloud에 배포
1. GitHub에 코드 푸시
2. [share.streamlit.io](https://share.streamlit.io) 접속
3. GitHub 저장소 연결
4. `app.py` 선택 후 배포

**주의**: Streamlit Cloud에서도 `.streamlit/secrets.toml` 설정 필요

## 💡 팁

- 데이터를 수정하면 Streamlit을 새로고침하면 자동으로 반영됨
- 캐시 문제 시: Streamlit 앱 재시작
- API 오류 시: Supabase 프로젝트 상태 확인

## 📄 라이선스

개인 프로젝트

## 👤 작성자

Claude AI Assistant

---

**최종 업데이트**: 2026-06-04

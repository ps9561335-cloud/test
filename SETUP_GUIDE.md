# 홈앤쇼핑 상품상세 매출현황 대시보드 - 환경설정 가이드

## 📋 프로젝트 개요

Streamlit과 Supabase를 연동한 실시간 매출 현황 대시보드입니다.

**핵심 기능:**
- Supabase 데이터베이스에서 실시간 매출 데이터 조회
- 일별 주문완료율 추이 시각화
- 요일별 매출 비중 분석
- 어제 대비 증감률 표시

---

## 🛠️ 초기 설정 단계

### 1단계: 로컬 환경 준비

#### 필요한 프로그램 설치
```bash
# Python 3.8 이상 필요
python --version

# 필수 패키지 설치
pip install streamlit pandas plotly requests
```

#### 프로젝트 폴더 구조
```
C:\hns\
├── app.py                 # 메인 Streamlit 앱
├── .streamlit/
│   └── secrets.toml      # Supabase 설정 (보안)
├── .env.example          # 환경변수 템플릿
├── data/
│   └── sales.csv         # 원본 매출 데이터 (참고용)
├── check_data.py         # Supabase 데이터 확인 스크립트
├── verify_app_data.py    # 앱 데이터 검증 스크립트
├── .mcp.json            # Supabase MCP 설정
└── README.md            # 프로젝트 설명
```

---

## 🌐 Supabase 연동 설정

### 2단계: Supabase 프로젝트 준비

1. **Supabase 계정 생성**
   - https://app.supabase.com 접속
   - 새 프로젝트 생성

2. **프로젝트 URL 및 API 키 확인**
   - 프로젝트 설정 → API 탭
   - `Project URL` 복사
   - `publishable key` (sb_publishable_*로 시작) 복사

### 3단계: Supabase 데이터베이스 설정

#### SQL로 테이블 생성
```sql
CREATE TABLE sales (
  id BIGSERIAL PRIMARY KEY,
  날짜 DATE NOT NULL UNIQUE,
  상품상세진입PV BIGINT,
  주문서진입PV BIGINT,
  주문완료PV BIGINT,
  상품상세매출 BIGINT,
  "주문완료율(%)" NUMERIC,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Row Level Security 비활성화 (공개 읽기 가능)
ALTER TABLE sales DISABLE ROW LEVEL SECURITY;
```

#### 데이터 로드
- Supabase Studio → SQL Editor
- 제공된 INSERT 문으로 매출 데이터 입력
- 또는 `sales_dashboard_data.csv` 파일 업로드

---

## 🔑 Streamlit 환경변수 설정

### 4단계: secrets.toml 파일 생성

#### 파일 위치
```
C:\hns\.streamlit\secrets.toml
```

#### 파일 내용
```toml
# Supabase Configuration
[supabase]
url = "YOUR_SUPABASE_URL"
key = "YOUR_SUPABASE_KEY"
table_name = "sales"
```

**값 대체하기:**
- `YOUR_SUPABASE_URL`: Supabase 프로젝트 URL
  - 예: `https://oqnzclzlrmplbkjtjfny.supabase.co`
- `YOUR_SUPABASE_KEY`: Publishable API Key
  - 예: `sb_publishable_cGySSKnrJ_jL-tfg2FnQZA_32V_ZAlo`

#### 파일 생성 방법
**방법 1: 메모장 사용**
```
1. C:\hns\.streamlit 폴더 생성
2. 폴더 내에 새 파일 생성
3. 파일명: secrets.toml
4. 위의 내용 입력 후 저장
```

**방법 2: 터미널 사용**
```powershell
# PowerShell
New-Item -ItemType Directory -Force -Path "C:\hns\.streamlit"
Set-Content -Path "C:\hns\.streamlit\secrets.toml" -Value @"
[supabase]
url = "YOUR_URL"
key = "YOUR_KEY"
table_name = "sales"
"@
```

---

## 🚀 Streamlit 앱 실행

### 5단계: 앱 시작

```bash
# 프로젝트 폴더로 이동
cd C:\hns

# Streamlit 앱 실행
streamlit run app.py
```

**앱이 열리는 곳:**
```
Local URL: http://localhost:8501
```

### 앱 기능

**메트릭 카드 (상단)**
- 오늘 주문완료율
- 어제 주문완료율
- 오늘 매출
- 어제 매출
- 어제 대비 증감률

**차트 (하단)**
- 일별 주문완료율 추이 (라인 차트)
- 최근 30일 요일별 매출 비중 (파이 차트)

---

## 📊 데이터 수정 및 반영 확인

### 6단계: 데이터 변경 테스트

#### Supabase에서 데이터 수정
1. https://app.supabase.com 접속
2. 프로젝트 선택 → SQL Editor
3. sales 테이블의 데이터 수정

**데이터 수정 예시:**
```sql
UPDATE sales SET 상품상세매출 = 15000000 WHERE 날짜 = '2026-06-04';
```

#### Streamlit에 반영 확인
1. 브라우저에서 `http://localhost:8501` 새로고침
2. Streamlit이 자동으로 최신 데이터를 로드
3. 메트릭 값이 변경되었는지 확인

---

## 🔧 유용한 스크립트

### 데이터 확인 스크립트
```bash
# 최근 3개 매출 데이터 확인
python check_data.py

# Streamlit이 로드할 데이터 검증
python verify_app_data.py
```

---

## 🔐 보안 사항

### 환경변수 관리
- `secrets.toml`: ✅ 로컬에만 저장 (`.gitignore` 등록)
- GitHub: ❌ API 키 업로드 금지
- `.env.example`: ✅ 템플릿만 커밋

### .gitignore 설정
```
.streamlit/secrets.toml
.env
.env.local
```

---

## 📝 파일별 역할

| 파일명 | 용도 |
|--------|------|
| `app.py` | 메인 Streamlit 대시보드 앱 |
| `.streamlit/secrets.toml` | Supabase 연결 정보 (로컬) |
| `.env.example` | 환경변수 템플릿 (레퍼런스) |
| `.mcp.json` | Supabase MCP 서버 설정 |
| `check_data.py` | 데이터 조회 검증 |
| `verify_app_data.py` | 앱 로드 데이터 검증 |
| `data/sales.csv` | 원본 매출 데이터 |

---

## 🐛 문제 해결

### 문제: "st.secrets" 오류
```
KeyError: 'supabase'
```
**해결방법:**
- `.streamlit/secrets.toml` 파일 확인
- 파일 위치: `C:\hns\.streamlit\secrets.toml`
- 파일 내용 TOML 형식 확인

### 문제: Supabase 연결 실패
```
Connection error
```
**해결방법:**
1. Supabase URL 확인
2. API Key 확인
3. 테이블 RLS 비활성화 확인
4. 네트워크 연결 확인

### 문제: 데이터가 표시되지 않음
```bash
# Supabase 데이터 확인
python verify_app_data.py

# 앱 캐시 초기화 (Streamlit 재시작)
# 브라우저 개발자 도구에서 캐시 클리어
```

---

## 📌 주요 명령어 정리

```bash
# 프로젝트 폴더 이동
cd C:\hns

# Streamlit 실행
streamlit run app.py

# 데이터 확인
python verify_app_data.py

# Git 커밋 및 푸시
git status
git add .
git commit -m "메시지"
git push origin main
```

---

## 🎯 다음 단계

1. ✅ Supabase 프로젝트 생성
2. ✅ secrets.toml 파일 생성
3. ✅ Streamlit 앱 실행
4. ✅ 데이터 확인
5. ⬜ 추가 기능 개발 (필요시)
   - 데이터 필터링
   - 날짜 범위 선택
   - CSV 다운로드
   - 실시간 알림

---

## 📞 참고 자료

- **Streamlit 공식 문서**: https://docs.streamlit.io
- **Supabase 공식 문서**: https://supabase.com/docs
- **GitHub 저장소**: https://github.com/ps9561335-cloud/test

---

**마지막 업데이트:** 2026-06-04
**작성자:** Claude AI

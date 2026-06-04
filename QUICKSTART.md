# 🚀 빠른 시작 가이드

## 5분 안에 시작하기

### 1️⃣ 파이썬 패키지 설치
```bash
pip install streamlit pandas plotly requests
```

### 2️⃣ Supabase 설정 파일 생성

**파일 위치:** `C:\hns\.streamlit\secrets.toml`

**파일 내용:**
```toml
[supabase]
url = "https://YOUR_PROJECT.supabase.co"
key = "sb_publishable_YOUR_KEY"
table_name = "sales"
```

### 3️⃣ 앱 실행
```bash
cd C:\hns
streamlit run app.py
```

### 4️⃣ 브라우저 확인
- 자동으로 `http://localhost:8501` 열림
- 매출 현황 대시보드 확인 ✅

---

## 📊 데이터 수정하기

### Supabase에서 수정
```sql
-- 예: 2026-06-04 매출을 20,000,000으로 변경
UPDATE sales SET 상품상세매출 = 20000000 
WHERE 날짜 = '2026-06-04';
```

### Streamlit에서 확인
1. 브라우저 새로고침 (F5)
2. 변경된 매출이 즉시 표시됨 ✅

---

## ⚠️ 주의사항

- ❌ `secrets.toml` 파일을 GitHub에 업로드하지 마세요
- ✅ `.gitignore`에 이미 등록됨
- 🔑 API Key는 절대 공개하지 마세요

---

## 🆘 문제 해결

| 문제 | 해결방법 |
|------|---------|
| `st.secrets` 오류 | `secrets.toml` 파일 위치 확인 |
| 연결 실패 | Supabase URL/Key 확인 |
| 데이터 안 보임 | Supabase 테이블 RLS 비활성화 확인 |

더 자세한 설정은 `SETUP_GUIDE.md` 참고

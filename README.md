# my_bot — 출근길 브리핑 & AI 슬랙 봇

파이썬 심화 과정(1~5차시)을 통해 단계적으로 제작·배포한 **슬랙 출근길 브리핑 및 LLM AI 에이전트 봇**입니다.  
실시간 주가·기상청 날씨·오늘의 운세를 하나의 브리핑으로 자동 발송하고, 슬랙에서 슬래시 명령(`/stock`, `/briefing`)과 `@봇` 멘션 자유 질문에 답합니다.

---

## 주요 기능

| 차시 | 기능 | 핵심 모듈 | 설명 |
|---|---|---|---|
| **1차시** | 실시간 미국 주가 조회 | `app/config.py`, `app/stock.py` | Finnhub API 연동, HTTP 상태 코드·타임아웃·없는 종목(`c=0`) 예외 처리 |
| **2차시** | 슬랙 봇 `/stock` 명령 | `bot.py` | Slack Bolt(Socket Mode) 연결, `ack()` → 최대 3종목 조회 → `respond()` |
| **3차시** | 동네 날씨 요약 & 오늘의 운세 | `app/weather.py`, `app/fortune.py` | 기상청 단기예보(`getVilageFcst`) 4단계 데이터 처리(선별·변환·이상값 필터링·요약) 및 날짜 시드(`random.Random`) 기반 별자리 운세 |
| **4차시** | 출근길 브리핑 & 자동 발송 | `app/briefing.py`, `send_briefing.py`, `.github/workflows/briefing.yml` | 날씨·주가·운세 통합(섹션별 `safe()` 장애 격리), Slack Webhook 발송, GitHub Actions 평일 오전 06:30(KST) 예약 실행 |
| **5차시** | AI 에이전트 & `@멘션` 응답 | `app/agent.py`, `bot.py` | Gemini OpenAI 호환 API + Function Calling 5단계 루프, 슬랙 `@봇` 멘션 스레드 자동 답장 |

---

## 동작 구조

### 1. 평일 아침 자동 브리핑 (GitHub Actions)
```text
GitHub Actions (평일 06:30 KST / 수동 실행)
  └─ python send_briefing.py
       ├─ app/weather.py  (기상청 단기예보)
       ├─ app/stock.py    (Finnhub 실시간 주가)
       ├─ app/fortune.py  (별자리 오늘의 운세)
       └─ Slack Incoming Webhook → 슬랙 채널 자동 발송
```

### 2. 슬랙 인터랙티브 봇 & AI Function Calling (`bot.py`)
```text
Slack 사용자
  ├─ /stock TSLA AAPL        → get_quote() → 주가 요약 답장
  ├─ /briefing [종목...]      → build_briefing() → 출근길 브리핑 답장
  └─ @봇 오늘 우산 필요해?    → app/agent.py ask()
       1) 질문 + 도구 설명서(TOOLS) → Gemini API
       2) AI가 호출할 도구 선택 (tool_calls: get_weather / get_quote / get_fortune)
       3) 내 파이썬 코드(run_tool)가 실제 API 함수 실행
       4) 실행 결과(JSON)를 role="tool"로 AI에 재전달 (원본 assistant 메시지 보존)
       5) AI가 실제 수치 기반으로 한국어 답변 생성 → 슬랙 스레드 답장
```

---

## 프로젝트 구조

```text
my_bot/
├── .github/
│   └── workflows/
│       └── briefing.yml      # 평일 오전 06:30(KST) 자동 발송 워크플로
├── app/
│   ├── __init__.py
│   ├── config.py             # .env 환경 변수 로딩 및 로깅 설정
│   ├── stock.py              # Finnhub 실시간 주가 조회·포맷
│   ├── weather.py            # 기상청 단기예보 발표 시각 계산·요약·포맷
│   ├── fortune.py            # 생일 기반 별자리 판별 및 일일 운세
│   ├── briefing.py           # 날씨·주가·운세 통합 출근길 브리핑 조합
│   └── agent.py              # Gemini API + Function Calling 에이전트
├── samples/                  # 키 없이 로컬 테스트용 샘플 JSON
│   ├── quote_TSLA.json
│   └── forecast_20261127.json
├── bot.py                    # Slack Socket Mode 봇 (/stock, /briefing, @멘션)
├── send_briefing.py          # Slack Webhook 브리핑 전송 (--dry-run 지원)
├── stock_report.py           # 관심 종목 일괄 조회 · 상승 종목 필터링 스크립트
├── check_01.py ~ check_05.py # 차시별 로컬 자동 점검 스크립트
├── requirements.txt          # Python 의존성 목록
└── .gitignore                # .env, 가상환경, 캐시, 학습 자료 폴더 제외
```

---

## 기술 스택

- **Language**: Python 3.12
- **Libraries**: `requests`, `python-dotenv`, `slack-bolt`
- **External APIs**:
  - [Finnhub Stock API](https://finnhub.io/) — 미국 주식 실시간 시세
  - [공공데이터포털 기상청 단기예보 조회서비스](https://www.data.go.kr/data/15084084/openapi.do) — 동네 기온·강수확률·강수형태
  - [Google Gemini API (OpenAI 호환 엔드포인트)](https://aistudio.google.com/) — LLM 응답 및 Function Calling
  - [Slack API](https://api.slack.com/) — Socket Mode, Slash Commands, Event Subscriptions(`app_mention`), Incoming Webhooks
- **Automation / CI**: GitHub Actions (`schedule` + `workflow_dispatch`)

---

## 설치 및 실행 방법

### 1. 가상환경 생성 및 패키지 설치
```powershell
python -m venv .py12_venv
.\.py12_venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. 환경 변수 설정 (`.env`)
프로젝트 루트에 `.env` 파일을 만들고 필요한 키와 설정을 입력합니다. *(`.env`는 `.gitignore`에 포함되어 Git에 올라가지 않습니다.)*

```dotenv
# 1차시 · Finnhub 주가 API
FINNHUB_API_KEY=your-finnhub-api-key

# 2차시 · Slack Socket Mode 봇
SLACK_BOT_TOKEN=xoxb-your-bot-token
SLACK_APP_TOKEN=xapp-your-app-token

# 3차시 · 기상청 단기예보 (Decoding 인증키 & 동네 격자 좌표) & 생일
KMA_SERVICE_KEY=your-kma-decoding-key
NX=60
NY=127
MY_BIRTHDAY=03-21

# 4차시 · Slack Incoming Webhook & 관심 종목
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/T000/B000/XXXX
MY_SYMBOLS=TSLA,AAPL

# 5차시 · Google Gemini API (OpenAI 호환)
GEMINI_API_KEY=your-gemini-api-key
LLM_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
LLM_MODEL=gemini-3.5-flash-lite
```

### 3. 기능별 실행
```powershell
# 개별 모듈 테스트
python -m app.stock
python -m app.weather
python -m app.fortune
python -m app.briefing
python -m app.agent "오늘 우산 필요해?"

# 브리핑 미리보기 / 슬랙 웹훅 실제 발송
python send_briefing.py --dry-run
python send_briefing.py

# 슬랙 봇 실행 (/stock, /briefing, @멘션)
python bot.py
```

### 4. 로컬 자동 점검 (외부 API 키 없이 실행 가능)
```powershell
python check_02.py   # 2차시 /stock 점검
python check_03.py   # 3차시 날씨·운세 점검
python check_04.py   # 4차시 브리핑·웹훅·Git·Actions 점검
python check_05.py   # 5차시 AI Function Calling·@멘션 점검
```

---

## GitHub Actions 자동 발송 설정

저장소의 **Settings → Secrets and variables → Actions**에 아래 값을 등록하면, PC를 꺼 두어도 매주 평일 오전 06:30(한국 시간)에 슬랙으로 브리핑이 발송됩니다. **Actions → `morning-briefing` → Run workflow**로 수동 실행할 수 있습니다.

| 구분 | 이름 | 설명 |
|---|---|---|
| **Secrets** | `FINNHUB_API_KEY` | Finnhub API 키 |
| **Secrets** | `KMA_SERVICE_KEY` | 기상청 단기예보 Decoding 인증키 |
| **Secrets** | `SLACK_WEBHOOK_URL` | Slack Incoming Webhook URL |
| **Variables** | `NX`, `NY` | 기상청 동네 격자 X, Y 좌표 |
| **Variables** | `MY_BIRTHDAY` | 별자리 운세용 생일 (`MM-DD`) |
| **Variables** | `MY_SYMBOLS` | 관심 종목 목록 (예: `TSLA,AAPL`) |

# 03차시 · 데이터 처리

> 기상청 단기예보를 받아 **내 동네 날씨 한 줄**로 요약하고, 생일로 **오늘의 운세**를 만드는 함수를 완성합니다.
> 이번 시간에 만든 `get_weather()` · `get_fortune()`은 4차시 브리핑 봇에서 그대로 사용합니다.

## 어디에 압축을 풀나요?

배포 ZIP 안의 `03차시_데이터처리/` 폴더만 기존 `my_bot/`에 복사합니다. ZIP을 `my_bot/` 전체에 덮어쓰지 마세요. `.env`와 가상환경(`.py12_venv`)이 지워질 수 있습니다.

```text
my_bot/
├── 01차시_API이해/            # 1차시 자료 (그대로 유지)
├── 02차시_슬랙봇/             # 2차시 자료 (그대로 유지)
├── 03차시_데이터처리/          # 이 폴더만 복사해서 추가
│   ├── examples/             # 실행 예제 3개
│   ├── exercise/             # 실습 시작본 (TODO) + 점검 + 샘플 데이터
│   ├── solution/             # 정답본 + 도전 정답
│   ├── README.md
│   └── kma_setup.md          # 공공데이터포털 활용 신청 · 격자 좌표 찾기
├── .py12_venv/               # 기존 가상환경 (그대로)
├── .env                      # 기존 키 + 기상청 항목 추가
├── app/
│   ├── config.py · stock.py  # 1차시 그대로
│   ├── weather.py            # ← 실습 미션 ①②에서 exercise/app/ 에서 복사
│   └── fortune.py            # ← 실습 미션 ②에서 exercise/app/ 에서 복사
├── samples/
│   └── forecast_20261127.json  # ← exercise/samples/ 에서 복사 (키 없이 실습용)
├── bot.py                    # 2차시 그대로
└── check_03.py               # ← exercise/ 에서 복사
```

모든 명령은 VS Code에서 **`my_bot/` 루트**를 열고, `.py12_venv`를 켠 터미널에서 실행합니다. 이번 차시는 **새로 설치할 라이브러리가 없습니다** (1차시의 `requests`, `python-dotenv`를 그대로 사용).

1·2차시를 완료하지 않았다면 `01차시_API이해/solution/app/`의 `__init__.py`, `config.py`, `stock.py`를 `my_bot/app/`에 먼저 복사합니다.

## 준비: 공공데이터포털 인증키

[kma_setup.md](kma_setup.md)를 따라 **기상청_단기예보 조회서비스** 활용 신청을 하고, 아래 4줄을 기존 `my_bot/.env` 맨 아래에 추가합니다. (`exercise/.env.kma.example` 참고, 1차시 `.env.example`을 복사했다면 이미 이름이 있으니 값만 채웁니다.)

```dotenv
KMA_SERVICE_KEY=여기에-Decoding-인증키
NX=60
NY=127
MY_BIRTHDAY=03-21
```

> 활용 신청 직후에는 키가 동작하기까지 1~2시간 걸릴 수 있습니다. 그동안은 **샘플 데이터**로 실습하면 됩니다. `check_03.py`는 키 없이 동작합니다.

## 예제 실행 (`examples/`)

| 파일 | 키 필요 | 내용 |
|---|---|---|
| `01_oneliners.py` | 없음 | 데이터 다룰 때 자주 쓰는 한 줄 코드 (Counter · 뒤집기 · 조건식 · 연쇄 비교 · join · pprint) |
| `02_explore_sample.py` | 없음 | 샘플 응답 구조를 pprint 로 보고, 항목 코드별 개수 세기 |
| `03_save_my_forecast.py` | 기상청 | 내 동네 실제 예보를 받아 `my_bot/samples/` 에 저장 (미션 ①의 TODO(1)(2) 후 실행) |

```bash
python "03차시_데이터처리/examples/01_oneliners.py"
python "03차시_데이터처리/examples/02_explore_sample.py"
python "03차시_데이터처리/examples/03_save_my_forecast.py"
```

## 실습 미션 ① 내 동네 예보 받아 오기

1. `exercise/app/weather.py` → `my_bot/app/`, `exercise/check_03.py` → `my_bot/`, `exercise/samples/forecast_20261127.json` → `my_bot/samples/` 로 복사합니다.
2. `.env`에 `KMA_SERVICE_KEY` · `NX` · `NY` · `MY_BIRTHDAY`를 추가합니다.
3. `app/weather.py`의 `TODO(1)(2)`로 `latest_base()`를 완성합니다.
4. `python check_03.py` → **미션 ①: 4/4 통과** 확인
5. (키 승인 후) `python "03차시_데이터처리/examples/03_save_my_forecast.py"` → 내 동네 예보 저장

## 실습 미션 ② 날씨 요약과 오늘의 운세

1. `app/weather.py`의 `TODO(3-1)~(3-3)`: `summarize()` 데이터 처리 4단계, `TODO(4)`: `format_weather()` 우산 문구
2. `exercise/app/fortune.py` → `my_bot/app/` 복사 후 `TODO(1)~(3)`
3. `python check_03.py` → **필수 20/20 통과** 확인 (샘플 데이터로 점검)
4. 실제 데이터로 실행합니다.

   ```bash
   python -m app.weather   # 기온 2~13°C · 강수확률 최대 70% · 강수 비 → 우산 꼭 챙기세요 ☔
   python -m app.fortune   # 같은 날 여러 번 실행해도 같은 결과
   ```

도전: `SKY` 값으로 "맑음 / 구름많음 / 흐림" 표시 추가 → `solution/challenge_sky.py` 참고 (my_bot 루트로 복사해 `python challenge_sky.py`)

## 데이터 처리 4단계

```text
1) 고르기   오늘 날짜(fcstDate) 의 항목만
2) 바꾸기   "7" → 7.0   (기상청 값은 모두 문자열)
3) 검증     -50 <= 기온 <= 50 만 (샘플의 104도 같은 이상값 제외)
4) 요약     최저·최고 기온, 최대 강수확률, 강수 형태, 우산 필요 여부
```

## 기상청 항목 코드

| category | 의미 | 처리 |
|---|---|---|
| `TMP` | 1시간 기온(°C) | `float` → 이상값 검사 |
| `POP` | 강수확률(%) | `int` → 60 이상이면 우산 |
| `PTY` | 강수 형태 | 0 없음 · 1 비 · 2 비/눈 · 3 눈 · 4 소나기 |
| `SKY` | 하늘 상태 | 1 맑음 · 3 구름많음 · 4 흐림 |
| `PCP` | 1시간 강수량 | `"강수없음"` 같은 문자열도 옴 |

발표 시각은 하루 8번(02·05·08·11·14·17·20·23시)이고, 발표 후 약 10분 뒤부터 조회됩니다. 발표 시각 이후의 시간대만 예보에 들어 있으므로, 오후에 실행하면 '오늘 남은 시간' 기준 요약이 됩니다. 4차시 아침 브리핑(새벽 발표 기준)에서는 하루 전체가 잡힙니다.

## 막히면 먼저 볼 곳

| 증상 | 확인할 것 |
|---|---|
| `No module named 'app'` | 현재 위치가 `my_bot/`이고 그 안에 `app/`이 있는지 |
| `app/weather.py 가 아직 1회차의 빈 파일` | `exercise/app/weather.py`를 `my_bot/app/`에 복사했는지 |
| `samples/forecast_20261127.json 있음` 실패 | json 파일을 `my_bot/samples/`에 복사했는지 |
| `SERVICE_KEY_IS_NOT_REGISTERED_ERROR` | 활용 신청 직후 → 1~2시간 뒤 재시도, **Decoding** 키인지 |
| `날씨 조회 실패: Expecting value` | 키 오류로 JSON 대신 XML이 옴 → 키 확인 |
| `기상청 오류: NO_DATA` | 발표 직후 10분 이내 · 날짜 오류 → `latest_base()` 확인 |
| 서버에서만 날짜가 하루 어긋남 | 서버는 UTC → `datetime.now(KST)` 사용 |

질문할 때는 인증키를 가리고 Zoom 채팅에 올려 주세요.

# 04차시 · 브리핑 봇 제작과 배포

> 1~3차시의 주가 · 날씨 · 운세 함수를 **출근길 브리핑 한 통**으로 합치고, Git/GitHub에 올린 뒤
> **GitHub Actions**로 평일 아침마다 슬랙에 자동 발송되게 예약합니다. 내 PC를 꺼 두어도 됩니다.

## 어디에 압축을 풀나요?

배포 ZIP 안의 `04차시_브리핑봇/` 폴더만 기존 `my_bot/`에 복사합니다. ZIP을 `my_bot/` 전체에 덮어쓰지 마세요.

```text
my_bot/
├── 01차시_API이해/ ~ 03차시_데이터처리/   # 지난 자료 (그대로 유지)
├── 04차시_브리핑봇/                        # 이 폴더만 복사해서 추가
│   ├── examples/  exercise/  solution/
│   ├── README.md
│   └── github_setup.md                    # 웹훅 · GitHub 저장소 · Secrets 설정
├── .github/workflows/briefing.yml         # ← 실습 미션 ② (exercise/.github 폴더째 복사)
├── .gitignore                             # ← exercise/.gitignore 로 교체 (.py12_venv/ 추가됨)
├── .py12_venv/  .env                      # 기존 가상환경 · 키 (+ SLACK_WEBHOOK_URL)
├── app/
│   ├── config.py  stock.py  weather.py  fortune.py   # 1~3차시 그대로
│   └── briefing.py                        # ← 실습 미션 ① (1차시 빈 파일을 덮어씀)
├── bot.py                                 # ← exercise/bot.py 로 교체 (/briefing 추가)
├── send_briefing.py                       # ← 실습 미션 ①
└── check_04.py                            # ← 점검 파일
```

모든 명령은 VS Code에서 **`my_bot/` 루트**를 열고 `.py12_venv`를 켠 터미널에서 실행합니다. **새로 설치할 라이브러리는 없습니다.** 대신 [Git](https://git-scm.com)이 설치되어 있어야 합니다 (`git --version`).

3차시를 끝내지 못했다면 `03차시_데이터처리/solution/app/`의 `weather.py`, `fortune.py`를 `my_bot/app/`에 먼저 복사합니다. 2차시 `bot.py`에 직접 작성한 내용이 있다면 교체 전에 백업합니다.

## 예제 실행 (`examples/`)

| 파일 | 키 필요 | 내용 |
|---|---|---|
| `01_join_demo.py` | 없음 | 섹션 모으기 → `"\n".join`, 하나가 실패해도 나머지는 보내는 `safe()`, 요일 구하기 |
| `02_cron_helper.py` | 없음 | 한국 시간 → cron 두 가지 표기 (`timezone` 사용 / UTC 환산) |

```bash
python "04차시_브리핑봇/examples/01_join_demo.py"
python "04차시_브리핑봇/examples/02_cron_helper.py" 06:30
```

## 실습 미션 ① 브리핑 한 통 만들고 보내기

1. `exercise/app/briefing.py` → `my_bot/app/`, `exercise/send_briefing.py` · `bot.py` · `check_04.py` → `my_bot/` 로 복사
2. `app/briefing.py`의 `TODO(1)~(3)`: 제목의 요일 → 주가 줄 컴프리헨션 → `"\n".join`
3. `send_briefing.py`의 `TODO(1)(2)`: 웹훅 POST → `200` + `"ok"` 확인
4. `bot.py`의 `TODO(1)(2)`: `/briefing` 명령 (`ack()` → `respond(build_briefing(...))`)
5. `python check_04.py` → **미션 ① 14개 모두 통과** 확인 (키 없이 점검)
6. 미리보기 → 실제 전송

   ```bash
   python send_briefing.py --dry-run   # 터미널에 브리핑 미리보기
   python send_briefing.py             # 슬랙 채널에 실제 1통 (SLACK_WEBHOOK_URL 필요)
   ```

7. (선택) 슬랙 앱에 `/briefing` 명령을 등록하고 `python bot.py` → 슬랙에서 `/briefing`, `/briefing AAPL NVDA`

`.env`에 추가할 줄은 `exercise/.env.webhook.example`을 참고합니다. 웹훅 URL 발급은 [github_setup.md](github_setup.md) 1단계에 있습니다.

## 실습 미션 ② GitHub Actions로 매일 아침 자동 발송

1. `exercise/.gitignore`로 루트 `.gitignore`를 교체하고, `exercise/.github/` 폴더를 **폴더째** `my_bot/`에 복사
2. `.github/workflows/briefing.yml`의 `TODO(1)` cron + timezone, `TODO(2)` Secrets 두 줄
3. `git init` → `git status`로 **`.env`가 목록에 없는지 확인** → `add` → `commit` → GitHub에 `push`
4. 저장소 **Settings → Secrets and variables → Actions** 에 Secrets 3개 · Variables 등록
5. **Actions** 탭 → `morning-briefing` → **Run workflow** → 슬랙 도착 확인
6. `python check_04.py` → **필수 23/23 통과**

자세한 화면 경로와 Git 명령은 [github_setup.md](github_setup.md)를 따라 합니다.

## cron 한눈에 보기

```text
"30 6 * * 1-5"  +  timezone: "Asia/Seoul"   →  한국 시간 월~금 06:30
 분 시 일 월 요일                               (요일 0=일 1=월 ... 5=금 6=토)
```

- `timezone` 줄이 없으면 **UTC 기준**입니다. 그때는 9시간을 빼고, 9시 전이면 요일도 하루 앞당깁니다 (`"30 21 * * 0-4"`).
- 예약 실행은 GitHub가 바쁠 때 수 분~수십 분 늦을 수 있습니다. 정각(:00)을 피하고 넉넉히 일찍 잡습니다.
- 공개(Public) 저장소는 60일 동안 활동이 없으면 예약 실행이 자동으로 꺼집니다. Actions 탭에서 다시 켤 수 있습니다.

## 막히면 먼저 볼 곳

| 증상 | 확인할 것 |
|---|---|
| `check_04.py` 실패 | `my_bot/`에서 실행했는지 → 실패한 TODO 번호 → solution 비교 |
| `git status`에 `.env`가 보임 | `.gitignore` 교체 확인. 이미 커밋했다면 `git rm --cached .env` 후 커밋, **키 재발급** |
| Actions 빨간 X · `환경 변수 … 가 비어 있습니다` | Secrets 이름 철자 (`.env`의 이름과 똑같이) |
| Actions는 초록인데 슬랙에 안 옴 | 웹훅 URL의 채널, Secrets의 `SLACK_WEBHOOK_URL` 값 |
| 예약 시각에 안 옴 | `timezone` 줄 들여쓰기, 수동 실행(Run workflow)은 되는지, 지연 가능성 |
| `push` 거절 (`rejected`) | 저장소를 README 없이 만들었는지, 원격 주소(`git remote -v`) |
| 날씨만 실패 | Secrets의 `KMA_SERVICE_KEY` (Decoding 키), Variables의 `NX` · `NY` |

질문할 때는 키 · 토큰 · 웹훅 URL을 가리고 Zoom 채팅에 올려 주세요.

# 웹훅 · GitHub · Actions 설정

## 1. 슬랙 웹훅 URL 받기 (자동 발송용)

2차시에 선택으로 만들었다면 그 URL을 그대로 씁니다.

| 단계 | 메뉴와 확인할 내용 |
|---|---|
| 1 | [Slack 앱 관리](https://api.slack.com/apps) → 2차시에 만든 내 앱 선택 |
| 2 | **Incoming Webhooks** → **Activate Incoming Webhooks** 켜기 |
| 3 | **Add New Webhook** (또는 Add New Webhook to Workspace) → 브리핑을 받을 채널 선택 → **허용** |
| 4 | `https://hooks.slack.com/services/...` URL 복사 → `my_bot/.env`의 `SLACK_WEBHOOK_URL` |

웹훅 URL은 비밀번호와 같습니다. 코드 · 워크플로 파일 · 채팅에 붙여 넣지 않습니다.

(선택) `/briefing` 명령: **Slash Commands** → **Create New Command** → `/briefing`, 설명 `출근길 브리핑`. Socket Mode라 Request URL은 비워 둡니다. 재설치 안내가 보이면 **Reinstall** 합니다.

## 2. Git으로 기록하고 GitHub에 올리기

1. [GitHub](https://github.com) 로그인 → 오른쪽 위 **+** → **New repository**
   - 이름 `my_bot`, **Private** 추천, *Add a README* 등은 **체크하지 않기** (빈 저장소)
2. `my_bot/` 터미널에서 (처음 한 번만 이름 · 이메일 설정)

```bash
git config --global user.name "내 이름"
git config --global user.email "GitHub 가입 이메일"

git init
git status                       # ← .env 와 .py12_venv/ 가 목록에 없어야 합니다!
git add .
git commit -m "출근길 브리핑 봇"
git branch -M main
git remote add origin https://github.com/<내아이디>/my_bot.git
git push -u origin main          # 처음엔 브라우저 로그인 창이 뜰 수 있어요
```

코드를 고친 뒤에는 `git add .` → `git commit -m "무엇을 바꿨는지"` → `git push` 세 줄이면 됩니다.

> `git status`에 `.env`가 보이면 **멈추고** `.gitignore`를 먼저 고칩니다. 이미 push까지 했다면 그 키는 공개된 것으로 보고 **모두 재발급**합니다.

## 3. Secrets와 Variables 등록

저장소 → **Settings** → **Secrets and variables** → **Actions**

| 탭 | 이름 | 값 | 이유 |
|---|---|---|---|
| Secrets | `FINNHUB_API_KEY` | `.env`와 같은 값 | 비밀 (로그에서도 `***`로 가려짐) |
| Secrets | `KMA_SERVICE_KEY` | `.env`와 같은 값 (Decoding) | 비밀 |
| Secrets | `SLACK_WEBHOOK_URL` | `.env`와 같은 값 | 비밀 |
| Variables | `NX`, `NY` | 내 동네 격자 좌표 | 공개돼도 되는 설정 (없으면 60, 127) |
| Variables | `MY_BIRTHDAY` · `MY_SYMBOLS` | `03-21` · `TSLA,AAPL` | 설정 (없으면 03-21 · TSLA) |

GitHub 서버에는 `.env`가 없습니다(올리지 않았으니까요). 워크플로의 `env:`가 Secrets/Variables 값을 환경 변수로 넣어 주고, `app/config.py`의 `get_env()`는 그 값을 그대로 읽습니다.

## 4. 실행 확인

1. 저장소 → **Actions** 탭 → 왼쪽 `morning-briefing` → **Run workflow** → **Run workflow**
2. 1분 안팎에 초록 체크 ✅ → 슬랙 채널에 브리핑 도착
3. 빨간 X ❌ → 실행 기록 클릭 → `python send_briefing.py` 단계를 펼쳐 로그 확인

예약 실행은 GitHub가 바쁠 때 늦어질 수 있고, 공개 저장소는 60일 동안 활동이 없으면 예약이 꺼집니다. 실패 알림 메일은 cron 줄을 마지막으로 수정한 사람에게 갑니다.

공식 문서: [Workflow 예약(schedule)](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) · [Secrets 사용](https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions) · [Slack Incoming Webhooks](https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks/)

# 실습 시작본

이 폴더의 파일을 기존 `my_bot/`의 같은 위치로 복사하세요. 1·2차시의 `app/config.py`, `app/stock.py`, `bot.py`, `.env`, `.py12_venv`는 그대로 둡니다.

| 이 폴더의 파일 | 복사할 위치 | 언제 |
|---|---|---|
| `app/weather.py` | `my_bot/app/weather.py` (1차시 빈 파일을 덮어씀) | 실습 미션 ① |
| `check_03.py` | `my_bot/check_03.py` | 실습 미션 ① |
| `samples/forecast_20261127.json` | `my_bot/samples/` | 실습 미션 ① |
| `app/fortune.py` | `my_bot/app/fortune.py` (1차시 빈 파일을 덮어씀) | 실습 미션 ② |

`python check_03.py`는 처음에는 실패 힌트를 보여 줍니다. 미션 ① 후 `미션 ①: 4/4`, 미션 ② 후 필수 `20/20`이 목표입니다. 키 없이 샘플 데이터로 점검합니다.

`.env.kma.example`은 기상청 항목의 견본입니다. 이 파일을 `.env`로 바꾸지 말고, 안의 줄만 기존 `my_bot/.env` 맨 아래에 붙여 넣으세요. 자세한 내용은 [3차시 안내](../README.md)를 참고하세요.

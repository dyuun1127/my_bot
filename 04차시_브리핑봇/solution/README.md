# 실습 정답본

비교만 하려면 원래 실습 파일은 덮어쓰지 말고 이 폴더의 파일을 옆에 열어 보세요.

정답을 실행하려면 실습 중인 파일을 먼저 백업한 뒤 `app/briefing.py`는 `my_bot/app/`에, `send_briefing.py` · `bot.py`는 `my_bot/`에, `.github/` 폴더와 `.gitignore`는 `my_bot/`에 복사하고 `python check_04.py`를 실행합니다.

정답 워크플로(`.github/workflows/briefing.yml`)는 `timezone: "Asia/Seoul"`로 한국 시간 월~금 06:30에 실행됩니다. UTC로 쓰고 싶다면 timezone 줄을 지우고 `"30 21 * * 0-4"`로 바꿉니다.

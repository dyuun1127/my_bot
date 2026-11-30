"""[3회차 도전 정답] SKY 값으로 '맑음/구름많음/흐림' 표시 추가하기

app/weather.py 를 직접 고치는 대신, 기존 함수를 그대로 가져와(재사용) 확장합니다.
실행 (my_bot 폴더, samples/forecast_20261127.json 필요):  python challenge_sky.py
"""
import json
from collections import Counter
from pathlib import Path

from app.weather import format_weather, summarize

SKY_TEXT = {"1": "맑음", "3": "구름많음", "4": "흐림"}


def main_sky(items: list[dict], today: str) -> str:
    """오늘 낮(06~18시) 동안 가장 많이 나온 하늘 상태"""
    skies = [it["fcstValue"] for it in items
             if it["fcstDate"] == today and it["category"] == "SKY" and "0600" <= it["fcstTime"] <= "1800"]
    if not skies:
        return "정보 없음"
    code = Counter(skies).most_common(1)[0][0]  # 가장 많이 나온 값
    return SKY_TEXT.get(code, "정보 없음")


if __name__ == "__main__":
    data = json.loads(Path("samples/forecast_20261127.json").read_text(encoding="utf-8"))
    items = data["response"]["body"]["items"]["item"]
    w = summarize(items, today="20261127")
    print(f"하늘 {main_sky(items, '20261127')} · {format_weather(w)}")

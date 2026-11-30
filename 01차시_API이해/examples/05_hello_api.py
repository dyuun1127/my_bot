"""Hello World API.  실행: python examples/05_hello_api.py

처음부터 진짜 API 로 가면 '키·네트워크 문제'와 '내 코드 문제'가 섞입니다.
그래서 가짜 → 공개 → 인증 API 순서로 한 단계씩 갑니다.
"""
import requests


# 1단계: 하드코딩된 '가짜 API' — 입력 → 출력 구조만 익히기
def fake_weather_api(city: str) -> dict:
    return {"city": city, "temp": 7, "status": 200}


print("1단계 가짜 API :", fake_weather_api("Seoul"))

# 2단계: 키가 필요 없는 공개 API 로 진짜 HTTP 요청
try:
    res = requests.get("https://api.github.com", timeout=5)  # timeout 은 항상 지정!
    print("2단계 상태 코드:", res.status_code)                  # 200 이면 성공
    print("2단계 응답 형식:", res.headers["Content-Type"])      # application/json
    print("2단계 응답 일부:", list(res.json())[:3])             # JSON → dict 의 키 3개
except requests.exceptions.RequestException as e:
    print("2단계 실패 (인터넷 연결 확인):", e)

# 3단계: 이제 키가 필요한 진짜 데이터 → examples/07_stock_simple.py

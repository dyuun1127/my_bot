"""가장 단순한 주가 조회 (예외 처리 없음).  실행: python examples/07_stock_simple.py

키를 틀리게 넣어 보고 어떤 일이 생기는지 확인한 뒤 app/stock.py 로 넘어갑니다.
"""
import os

import requests
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv(usecwd=True))  # 지금 폴더부터 위로 .env 찾기
key = os.getenv("FINNHUB_API_KEY") or input("Finnhub API 키를 붙여 넣으세요: ").strip()

res = requests.get(
    "https://finnhub.io/api/v1/quote",
    params={"symbol": "TSLA"},              # → ?symbol=TSLA 로 자동 변환
    headers={"X-Finnhub-Token": key},       # 키는 URL 보다 헤더에 (로그에 덜 남음)
    timeout=5,
)
print("상태 코드:", res.status_code)
data = res.json()
print("원본 응답:", data)
print(f"TSLA 현재가 ${data['c']:,.2f} ({data['dp']:+.2f}%)")

# 질문: 키를 틀리면? 인터넷이 끊기면? 없는 종목(XXXX)이면?
#  → 직접 바꿔서 실행해 보고, 어디서 어떤 오류가 나는지 확인해 보세요.

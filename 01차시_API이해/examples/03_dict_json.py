"""API 응답은 JSON 으로 와서 dict 가 됩니다.  실행: python examples/03_dict_json.py"""
import json
from pprint import pprint

# 1) JSON 문자열 → dict  (requests 에서는 res.json() 이 이 일을 대신 해 줍니다)
raw = '{"c": 412.3, "d": -3.21, "dp": -0.77, "pc": 415.51}'
quote = json.loads(raw)
print("type:", type(quote))
print("현재가 quote['c']        →", quote["c"])

# 2) 없는 키: ["키"] 는 KeyError, get() 은 None 또는 기본값
print("quote.get('h')           →", quote.get("h"))
print("quote.get('h', '정보 없음') →", quote.get("h", "정보 없음"))
try:
    quote["h"]
except KeyError as e:
    print("quote['h']               → KeyError:", e)

# 3) 중첩 구조 꺼내기 (기상청 응답과 같은 모양)
res = {"response": {"header": {"resultCode": "00"},
                    "body": {"items": {"item": [
                        {"category": "TMP", "fcstTime": "0600", "fcstValue": "7"},
                        {"category": "POP", "fcstTime": "0600", "fcstValue": "30"},
                        {"category": "TMP", "fcstTime": "0900", "fcstValue": "9"}]}}}}
print("\n전체 구조 먼저 보기:")
pprint(res, width=70)

items = res["response"]["body"]["items"]["item"]          # 한 단계씩 들어가기
temps = [it["fcstValue"] for it in items if it["category"] == "TMP"]
print("\n기온만 골라내기 →", temps)
print("숫자로 바꾸기   →", [float(t) for t in temps])

# 4) dict → JSON 문자열 (한글이 깨지지 않게 ensure_ascii=False)
print("\ndict → JSON   →", json.dumps({"도시": "서울", "기온": 7}, ensure_ascii=False))

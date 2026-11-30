"""상태 코드마다 대응 방법을 미리 정해 둡니다.  실행: python examples/06_status_codes.py"""

GUIDE = {
    200: ("성공", "값 검증 후 메시지 생성"),
    401: ("키가 없거나 틀림", "로그에 '키 확인' 남기고 None"),
    403: ("권한 없음", "로그에 '키 확인' 남기고 None"),
    404: ("주소(엔드포인트) 오류", "URL 오타 확인"),
    429: ("호출 한도 초과", "잠시 후 재시도, 호출 줄이기"),
    500: ("상대 서버 문제", "잠시 후 재시도 (우리 코드 문제 아님)"),
}


def explain(code: int) -> str:
    if code in GUIDE:
        meaning, action = GUIDE[code]
    elif 500 <= code < 600:
        meaning, action = GUIDE[500]
    else:
        meaning, action = "기타", "명세서의 오류 코드 표 확인"
    return f"{code}: {meaning:<14} → {action}"


for code in (200, 401, 404, 429, 500, 503):
    print(explain(code))

print("\n응답이 아예 없을 때 → requests.exceptions.Timeout / ConnectionError 를 except 로 잡기")
print("200 인데 값이 0 일 때 → 없는 종목. 값 검증으로 걸러내기")

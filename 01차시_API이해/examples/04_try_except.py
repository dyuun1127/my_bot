"""try / except / else / finally 실행 순서.  실행: python examples/04_try_except.py"""


def to_price(text: str) -> float | None:
    print(f"\n입력: {text!r}")
    try:
        value = float(text)               # 실패할 수 있는 코드
    except ValueError as e:               # 예상한 오류만 '구체적으로' 잡기
        print("  except  : 숫자가 아님 →", e)
        return None
    else:                                 # 오류가 없을 때만
        print("  else    : 변환 성공")
        return round(value, 2)
    finally:                              # 성공하든 실패하든 항상 (return 직전에도!)
        print("  finally : 변환 시도 끝")


print("결과:", to_price("412.345"))
print("결과:", to_price("N/A"))

# 정기평가 단골: 출력 순서 맞히기
# 성공 → try → else → finally
# 실패 → try → except → finally

# 하지 말 것: 모든 오류를 조용히 삼키기 (버그가 숨어서 찾기 어려워짐)
# try:
#     ...
# except:
#     pass

"""환경 변수(.env) 읽기 예제.  실행: python examples/02_env_demo.py

이 파일과 같은 폴더(또는 상위 폴더)에 .env 가 있으면 그 값을 읽습니다.
"""
import os

from dotenv import load_dotenv

load_dotenv()  # .env → 환경 변수

# 1) os.getenv: 없으면 None (조용히 넘어감 → 나중에 엉뚱한 곳에서 오류)
print("FINNHUB_API_KEY =", os.getenv("FINNHUB_API_KEY"))

# 2) 기본값 지정
print("NX =", os.getenv("NX", "60"))


# 3) 없으면 바로 알려 주는 get_env (app/config.py 에서 쓸 방식)
def get_env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if not value:
        raise RuntimeError(f"{name} 가 비어 있습니다")
    return value


try:
    get_env("THIS_KEY_DOES_NOT_EXIST")
except RuntimeError as e:
    print("예상한 오류:", e)

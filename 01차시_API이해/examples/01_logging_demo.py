# """print 와 logging 의 차이를 눈으로 확인하는 예제.  실행: python examples/01_logging_demo.py"""
import logging

print("=== print ===")
print("봇 시작")                    # 언제, 어디서, 얼마나 심각한지 알 수 없음
print("API 키가 잘못되었습니다")

print("\n=== logging ===")
logging.basicConfig(
    level=logging.INFO,  # INFO 이상(INFO, WARNING, ERROR)만 출력
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
log = logging.getLogger("demo")

log.debug("이건 안 보입니다 (DEBUG < INFO)")
log.info("봇 시작")
log.warning("요청이 너무 많습니다 (429)")
log.error("API 키가 잘못되었습니다 (401)")

# 해 보기: level=logging.WARNING 으로 바꾸면 어떤 줄이 사라질까요?

"""[정답] 관심 종목 여러 개를 한 번에 출력하기.  실행: python stock_report.py"""
from app.stock import format_quote, get_quote

MY_SYMBOLS = ["TSLA", "AAPL", "NVDA"]


def build_report(symbols: list[str]) -> str:
    lines = [format_quote(get_quote(s)) for s in symbols]
    return "\n".join(lines)


def rising_only(symbols: list[str]) -> str:
    quotes = [get_quote(s) for s in symbols]                    # API 는 종목당 한 번만
    rising = [format_quote(q) for q in quotes if q and q["change"] > 0]
    return "\n".join(rising) or "오늘 오른 종목이 없어요"


if __name__ == "__main__":
    print("== 관심 종목 ==")
    print(build_report(MY_SYMBOLS))
    print("\n== 상승 종목만 ==")
    print(rising_only(MY_SYMBOLS))

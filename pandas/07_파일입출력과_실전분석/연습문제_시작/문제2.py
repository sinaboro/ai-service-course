# 문제 2. Americano의 날짜별 판매 수량 합계를 구하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# 시작 파일은 "연습문제_시작" 폴더 안에 있고, cafe_sales.csv 는 한 단계 위(예제 폴더)에 있어요.
# 그래서 이 파일의 위치를 기준으로 경로를 만들어요. (어느 폴더에서 실행해도 동작 — 8장 1-2절)
HERE = Path(__file__).parent.parent

df = pd.read_csv(HERE / "cafe_sales.csv")
# TODO 1: ① product 열이 "Americano" 인 행만 골라 변수에 담아요
#         ② 날짜(date)별 qty 합계를 groupby 로 구하고 .astype(int) 로 정수로 바꿔 출력해요

# ▶ 이렇게 나오면 성공
#   date
#   2026-09-01    12
#   2026-09-02    15
#   2026-09-03     9
#   2026-09-04    14
#   Name: qty, dtype: int64

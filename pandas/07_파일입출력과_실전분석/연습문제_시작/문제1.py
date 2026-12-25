# 문제 1. cafe_sales.csv를 읽어 카테고리(category)별 총매출을 구하세요. (qty 빈 값은 0)

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# 시작 파일은 "연습문제_시작" 폴더 안에 있고, cafe_sales.csv 는 한 단계 위(예제 폴더)에 있어요.
# 그래서 이 파일의 위치를 기준으로 경로를 만들어요. (어느 폴더에서 실행해도 동작 — 8장 1-2절)
HERE = Path(__file__).parent.parent

df = pd.read_csv(HERE / "cafe_sales.csv")
# TODO 1: ① qty 열의 빈 값을 .fillna(0) 으로 채우고 .astype(int) 로 정수로 바꿔 다시 qty 열에 넣어요
#         ② qty × price 로 amount(매출) 열을 만들어요
#         ③ category 별 amount 합계를 groupby 로 구해 출력해요

# ▶ 이렇게 나오면 성공
#   category
#   Dessert     70000
#   Drink      340000
#   Name: amount, dtype: int64

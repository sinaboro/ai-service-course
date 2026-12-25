# 문제 3. 매장(store)별 총매출을 구해 store_total.csv로 저장한 뒤, 다시 읽어서 출력하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# 시작 파일은 "연습문제_시작" 폴더 안에 있고, cafe_sales.csv 는 한 단계 위(예제 폴더)에 있어요.
# 그래서 이 파일의 위치를 기준으로 경로를 만들어요. (어느 폴더에서 실행해도 동작 — 8장 1-2절)
HERE = Path(__file__).parent.parent

df = pd.read_csv(HERE / "cafe_sales.csv")
# TODO 1: ① qty 의 빈 값을 0 으로 채워 정수로 바꾸고, qty × price 로 amount 열을 만들어요
#         ② groupby("store", as_index=False) 로 매장별 amount 합계를 구해요 (as_index=False 는 store 를 보통 열로 남겨요)
#         ③ .to_csv(HERE / "store_total.csv", index=False, encoding="utf-8-sig") 로 저장해요
#         ④ 저장한 파일을 pd.read_csv 로 다시 읽어 출력해요

# ▶ 이렇게 나오면 성공
#        store  amount
#   0  Gangnam  173500
#   1  Hongdae  148000
#   2   Jamsil   88500

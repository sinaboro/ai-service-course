# 문제 7. [도전] data/orders.csv 와 data/products.csv 를 합쳐 카테고리별 매출(qty × price)을 구하고, 일자별 매출이 가장 큰 날짜와 그 매출을 출력하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"

# TODO 1: pd.read_csv 로 DATA / "orders.csv" 를 읽어 orders 에 담아요 (parse_dates=["date"] 로 날짜로 읽기)
products = pd.read_csv(DATA / "products.csv")

# TODO 2: ① orders.merge(products, on="product_id") 로 두 표를 합쳐요
#         ② qty × price 로 amount 열을 만들어요
#         ③ category 별 amount 합계를 출력해요

# TODO 3: ① date 별 amount 합계를 daily 에 담아요
#         ② daily.idxmax() 로 매출이 가장 큰 날짜, daily.max() 로 그 매출을 출력해요 (날짜 뒤에 .date() 를 붙이면 시각이 빠져요)

# ▶ 이렇게 나오면 성공
#   category
#   소모품      40000
#   주변기기    180000
#   Name: amount, dtype: int64
#   매출이 가장 큰 날: 2026-09-05 90000

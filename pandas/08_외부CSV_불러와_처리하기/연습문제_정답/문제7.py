# 문제 7. [도전] data/orders.csv 와 data/products.csv 를 합쳐 카테고리별 매출(qty × price)을 구하고, 일자별 매출이 가장 큰 날짜와 그 매출을 출력하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"

orders = pd.read_csv(DATA / "orders.csv", parse_dates=["date"])
products = pd.read_csv(DATA / "products.csv")

m = orders.merge(products, on="product_id")       # 공통 열 product_id 로 연결
m["amount"] = m["qty"] * m["price"]
print(m.groupby("category")["amount"].sum())

daily = m.groupby("date")["amount"].sum()         # 날짜별 매출
print("매출이 가장 큰 날:", daily.idxmax().date(), daily.max())  # .date(): 시각 빼고 날짜만

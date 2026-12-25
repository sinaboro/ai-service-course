# 문제 4. cafe_sales.csv 를 읽어 shape, 열 이름 목록, 열별 빈 값 개수를 출력하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# cafe_sales.csv 는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
HERE = Path(__file__).parent.parent

df = pd.read_csv(HERE / "cafe_sales.csv")
# TODO 1: ① df.shape 를 출력해요
#         ② df.columns.tolist() 로 열 이름 목록을 출력해요
#         ③ df.isna().sum() 으로 열마다 빈 값이 몇 개인지 출력해요

# ▶ 이렇게 나오면 성공
#   (15, 6)
#   ['date', 'store', 'category', 'product', 'qty', 'price']
#   date        0
#   store       0
#   category    0
#   product     0
#   qty         1
#   price       0
#   dtype: int64

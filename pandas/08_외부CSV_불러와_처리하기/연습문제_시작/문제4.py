# 문제 4. data/monthly 폴더의 모든 CSV를 합쳐서 상품별 총 판매 수량을 많은 순으로 출력하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# 시작 파일은 "연습문제_시작" 폴더 안에 있고, data 폴더는 한 단계 위(예제 폴더)에 있어요.
# 그래서 이 파일의 위치를 기준으로 경로를 만들어요. (어느 폴더에서 실행해도 동작 — 1-2절)
DATA = Path(__file__).parent.parent / "data"

# TODO 1: ① sorted((DATA / "monthly").glob("*.csv")) 로 폴더 안의 CSV 파일 목록을 만들어요
#         ② 파일마다 pd.read_csv 로 읽어 리스트에 모으고, pd.concat(리스트, ignore_index=True) 로 합쳐요
#         ③ product 별 qty 합계를 구하고 많은 순으로 정렬해 출력해요

# ▶ 이렇게 나오면 성공
#   product
#   Americano    61
#   Latte        25
#   Tea          11
#   Cake          7
#   Name: qty, dtype: int64

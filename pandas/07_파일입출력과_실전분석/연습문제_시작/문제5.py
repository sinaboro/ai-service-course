# 문제 5. date 열을 날짜로 읽어서 요일별 총 판매 수량을 구하세요. (qty 빈 값은 0)

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# cafe_sales.csv 는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
HERE = Path(__file__).parent.parent

# TODO 1: ① pd.read_csv(HERE / "cafe_sales.csv", parse_dates=["date"]) 로 date 열을 날짜로 읽어 df 에 담아요
#         ② qty 의 빈 값을 0 으로 채우고 정수로 바꿔요
#         ③ df["date"].dt.day_name() 으로 요일 이름 열 weekday 를 만들어요
#         ④ weekday 별 qty 합계를 groupby 로 구해 출력해요

# ▶ 이렇게 나오면 성공
#   weekday
#   Friday       25
#   Saturday     11
#   Thursday     14
#   Tuesday      23
#   Wednesday    31
#   Name: qty, dtype: int64

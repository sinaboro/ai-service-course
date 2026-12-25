# 문제 4. data/members_clean.csv 의 visits 를 cut 으로 "가끔"(1 ~ 4), "보통"(5 ~ 9), "단골"(10 이상) 세 구간으로 나누고, 구간별 회원 수와 평균 만족도(소수 2자리)를 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "members_clean.csv")

# TODO 1: ① pd.cut(visits 열, bins=[경계 4개], labels=[이름 3개]) 로 level 열을 만들어요 (경계 [0, 4, 9, 100] → 1 ~ 4, 5 ~ 9, 10 이상. 오른쪽 끝을 포함해요)
#         ② level 열에 .value_counts().sort_index() 를 써서 구간별 회원 수를 출력해요
#         ③ groupby("level", observed=True) 로 satisfaction 평균을 구해 .round(2) 로 출력해요

# ▶ 이렇게 나오면 성공
#   level
#   가끔    13
#   보통    25
#   단골    22
#   Name: count, dtype: int64
#   level
#   가끔    2.46
#   보통    3.36
#   단골    4.41
#   Name: satisfaction, dtype: float64

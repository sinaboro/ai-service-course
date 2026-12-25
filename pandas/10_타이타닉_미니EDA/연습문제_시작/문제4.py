# 문제 4. data/titanic_clean.csv 의 요금(Fare)을 qcut 으로 같은 인원씩 4등급(싼 것부터 "D", "C", "B", "A")으로 나누고, 등급별 승객 수와 생존율(%)을 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "titanic_clean.csv")

# TODO 1: ① pd.qcut(Fare 열, q=4, labels=["D", "C", "B", "A"]) 로 FareGrade 열을 만들어요 (싼 것부터 같은 인원씩 4등분)
#         ② FareGrade 열에 .value_counts().sort_index() 를 써서 등급별 승객 수를 출력해요
#         ③ groupby("FareGrade", observed=True) 로 Survived 평균을 구하고 100 을 곱해 .round(1) 로 출력해요

# ▶ 이렇게 나오면 성공
#   FareGrade
#   D    223
#   C    224
#   B    222
#   A    222
#   Name: count, dtype: int64
#   FareGrade
#   D    19.7
#   C    30.4
#   B    45.5
#   A    58.1
#   Name: Survived, dtype: float64

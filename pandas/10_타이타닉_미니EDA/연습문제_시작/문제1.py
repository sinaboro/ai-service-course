# 문제 1. data/titanic.csv 에서 빈 값이 있는 열만 골라, 빈 값 비율(%)을 소수 1자리로 큰 순서대로 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "titanic.csv")

# TODO 1: ① df.isna().mean() 에 100 을 곱해 열마다 빈 값 비율(%)을 구해요 (True 를 1 로 본 평균 = 비율)
#         ② 비율이 0 보다 큰 열만 남겨요
#         ③ .sort_values(ascending=False).round(1) 로 큰 순서로 출력해요

# ▶ 이렇게 나오면 성공
#   Cabin       77.1
#   Age         19.9
#   Embarked     0.2
#   dtype: float64

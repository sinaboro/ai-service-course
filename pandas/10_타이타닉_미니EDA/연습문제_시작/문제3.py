# 문제 3. data/titanic_clean.csv 에서 객실 등급(Pclass)별 평균 요금, 평균 나이, 생존율(%)을 한 표로 만들어 소수 1자리로 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "titanic_clean.csv")

# TODO 1: ① df.groupby("Pclass").agg(...) 로 fare(Fare 평균), age(Age 평균), survival(Survived 평균) 세 열을 만들어요
#         ② survival 열에 100 을 곱해 % 로 바꿔요
#         ③ .round(1) 로 소수 1자리까지 출력해요

# ▶ 이렇게 나오면 성공
#           fare   age  survival
#   Pclass                      
#   1       84.2  38.3      63.0
#   2       20.7  29.9      47.3
#   3       13.7  24.8      24.2

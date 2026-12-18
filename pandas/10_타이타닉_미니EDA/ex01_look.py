# ex01_look.py : EDA 1단계 — 데이터 살펴보기 (크기 · 열 · 자료형 · 빈 값 비율 · 요약)
#   타이타닉 승객 891명 기록. 열 뜻은 교안 표를 보세요 (Survived 1 = 생존)
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "titanic.csv")

print(df.shape)
print(df.head(3)[["PassengerId", "Survived", "Pclass", "Sex", "Age", "Fare"]])
print(df.dtypes)

# 빈 값 비율(%) : isna().mean() 은 True 비율 → × 100
missing = (df.isna().mean() * 100).round(1)
print(missing[missing > 0].sort_values(ascending=False))   # 빈 값이 있는 열만

print("전체 생존율:", round(df["Survived"].mean() * 100, 1), "%")  # 0/1 의 평균 = 1 의 비율
print(df[["Age", "Fare"]].describe().round(1))

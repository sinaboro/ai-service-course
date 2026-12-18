# ex02_clean.py : EDA 2단계 — 정리하기 (버릴 열 · 채울 열 정하기) → data/titanic_clean.csv
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "titanic.csv")

# 1) Cabin(객실 번호)은 77% 가 비어 있어요 → 채우면 대부분 지어낸 값이라 열을 버려요
#    Ticket(표 번호) · Name 은 분석 질문에 쓰지 않아서 함께 버려요
df = df.drop(columns=["Cabin", "Ticket", "Name"])

# 2) Embarked(탄 항구) 빈 값 2개 → 가장 많은 값(최빈값 mode)으로
top = df["Embarked"].mode()[0]           # mode() 는 Series 라서 [0] 으로 첫 값
df["Embarked"] = df["Embarked"].fillna(top)

# 3) Age 빈 값 177개 → 전체 중앙값 하나보다 "성별 · 등급이 같은 사람들의 중앙값" 이 더 그럴듯해요
#    transform: 그룹별 중앙값을 원래 행 수 그대로 돌려줘요 → 행마다 자기 그룹 값
group_median = df.groupby(["Sex", "Pclass"])["Age"].transform("median")
print(df.groupby(["Sex", "Pclass"])["Age"].median())   # 그룹별 중앙값 표
df["Age"] = df["Age"].fillna(group_median)

print("남은 빈 값:", df.isna().sum().sum())
df.to_csv(DATA / "titanic_clean.csv", index=False)
print(df.shape, "→ 저장:", "data/titanic_clean.csv")

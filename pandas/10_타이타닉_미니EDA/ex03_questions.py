# ex03_questions.py : EDA 3단계 — 질문하고 답하기 (그룹별 생존율)
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "titanic_clean.csv")     # ex02 가 만든 정리된 파일

# Survived 는 0/1 이라서 mean() 이 곧 생존율이에요 → × 100 해서 %
# 질문 1) 여자가 더 많이 살았나?
print((df.groupby("Sex")["Survived"].mean() * 100).round(1))

# 질문 2) 객실 등급(1등석이 가장 비쌈)에 따라 다른가?
print((df.groupby("Pclass")["Survived"].mean() * 100).round(1))

# 질문 3) 성별 × 등급을 함께 보면? → 피벗 표
pt = df.pivot_table(index="Sex", columns="Pclass", values="Survived", aggfunc="mean")
print((pt * 100).round(1))

# 질문 4) 아이가 먼저 구조됐나? → 나이를 구간으로 나눠서
df["AgeGroup"] = pd.cut(df["Age"], bins=[0, 12, 19, 39, 59, 100],
                        labels=["어린이", "청소년", "청년", "중년", "노년"])
print((df.groupby("AgeGroup", observed=True)["Survived"].mean() * 100).round(1))

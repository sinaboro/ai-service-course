# ex04_cut_qcut.py : 구간 나누기 — cut(내가 정한 경계로) · qcut(같은 인원씩 등급으로)
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "members_clean.csv")

# cut: 경계 [0, 29, 39, 49, 100] → (0, 29], (29, 39] ... 오른쪽 끝을 포함해요
df["age_group"] = pd.cut(df["age"], bins=[0, 29, 39, 49, 100],
                         labels=["20대 이하", "30대", "40대", "50대 이상"])
print(df["age_group"].value_counts().sort_index())   # 구간 순서대로

# qcut: 값 순서로 줄 세워 4등분 → 등급마다 사람 수가 비슷해요
df["grade"] = pd.qcut(df["spend"], q=4, labels=["D", "C", "B", "A"])
print(df["grade"].value_counts().sort_index())

# 구간을 만들면 groupby 기준으로 쓸 수 있어요
print(df.groupby("age_group", observed=True)["spend"].mean().round())
print(df.groupby("grade", observed=True)["visits"].mean().round(1))

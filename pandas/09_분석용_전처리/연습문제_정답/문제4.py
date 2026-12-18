# 문제 4. data/members_clean.csv 의 visits 를 cut 으로 "가끔"(1 ~ 4), "보통"(5 ~ 9), "단골"(10 이상) 세 구간으로 나누고, 구간별 회원 수와 평균 만족도(소수 2자리)를 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "members_clean.csv")

# 경계 [0, 4, 9, 100] → (0, 4], (4, 9], (9, 100] : 오른쪽 끝을 포함해요
df["level"] = pd.cut(df["visits"], bins=[0, 4, 9, 100], labels=["가끔", "보통", "단골"])
print(df["level"].value_counts().sort_index())
print(df.groupby("level", observed=True)["satisfaction"].mean().round(2))

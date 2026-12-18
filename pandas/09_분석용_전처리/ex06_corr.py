# ex06_corr.py : 상관관계(corr) — 두 열이 "함께 움직이는 정도" 를 -1 ~ 1 로
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "members_clean.csv")

num = df[["age", "visits", "spend", "satisfaction"]]   # 숫자 열만 골라요
print(num.corr().round(2))                            # 열 × 열 상관계수 표

# 만족도와의 상관만 꺼내 큰 순으로 (자기 자신 1.0 은 빼요)
target = num.corr()["satisfaction"].drop("satisfaction")
print(target.sort_values(ascending=False).round(2))

# ⚠ 이상치가 상관을 흔들어요: visits 이상치(60) 를 뺀 뒤 다시 계산
normal = num[num["visits"] < 30]
print("visits ↔ satisfaction (이상치 포함):", round(num["visits"].corr(num["satisfaction"]), 2))
print("visits ↔ satisfaction (이상치 제외):", round(normal["visits"].corr(normal["satisfaction"]), 2))

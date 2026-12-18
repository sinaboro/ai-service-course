# ex05_dummies_scale.py : 머신러닝용 숫자 표 만들기 — 원-핫 인코딩(get_dummies) · 스케일링
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "members_clean.csv")

# 원-핫 인코딩: 글자 열 하나 → 값마다 0/1 열 여러 개 (모델은 글자를 계산 못 해요)
X = pd.get_dummies(df, columns=["gender", "region", "channel"], dtype=int)
print(X.columns.tolist())
print(X[["member_id", "gender_F", "gender_M", "region_서울"]].head(3))

# 최소-최대 스케일링: (값 - 최소) / (최대 - 최소) → 0 ~ 1 사이로 (열마다 단위를 맞춰요)
#   ⚠ 이상치가 있으면 최대가 너무 커서 나머지 값이 0 근처로 몰려요 (spend_mm 을 보세요 → ex03 으로 먼저 처리)
for col in ["visits", "spend"]:
    X[col + "_mm"] = (X[col] - X[col].min()) / (X[col].max() - X[col].min())
# 표준화: (값 - 평균) / 표준편차 → 평균 0, 표준편차 1
X["age_z"] = (X["age"] - X["age"].mean()) / X["age"].std()

print(X[["visits", "visits_mm", "spend", "spend_mm", "age", "age_z"]].head(3).round(2))
print("visits_mm 범위:", X["visits_mm"].min(), "~", X["visits_mm"].max())
# 평균은 0.0000…01 같은 아주 작은 수라서 abs(절댓값)로 -0.0 표시를 막아요
print("age_z 평균 · 표준편차:", abs(round(X["age_z"].mean(), 2)), round(X["age_z"].std(), 2))

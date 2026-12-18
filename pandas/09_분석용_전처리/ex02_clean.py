# ex02_clean.py : 전처리 2단계 — 중복 지우기 · 글자 금액을 숫자로 · 빈 값 채우기
#   정리한 결과는 data/members_clean.csv 로 저장해요 (ex03 ~ ex06 이 이 파일을 써요)
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "members.csv")

# 1) 중복 행 지우기 (처음 나온 행만 남겨요)
df = df.drop_duplicates()
print("중복 제거 후:", df.shape)

# 2) "12,000원" → 12000 : 쉼표 · "원" 을 지우고 숫자로
text = df["spend"].str.replace(",", "").str.replace("원", "")
# to_numeric: 글자 → 숫자. errors="coerce" 는 숫자로 못 바꾸는 값("없음")을 빈 값(NaN)으로
df["spend"] = pd.to_numeric(text, errors="coerce")
print("spend 자료형:", df["spend"].dtype)

# 3) 빈 값 채우기: 평균은 이상치에 끌려가니 중앙값(median)으로
print("채우기 전 빈 값:", df[["age", "spend"]].isna().sum().tolist())
df["age"] = df["age"].fillna(df["age"].median())
df["spend"] = df["spend"].fillna(df["spend"].median())
df["age"] = df["age"].astype(int)
df["spend"] = df["spend"].astype(int)
print("채운 뒤 빈 값:", df.isna().sum().sum())

df.to_csv(DATA / "members_clean.csv", index=False, encoding="utf-8-sig")
print(df.head(3))
print("저장:", "data/members_clean.csv")

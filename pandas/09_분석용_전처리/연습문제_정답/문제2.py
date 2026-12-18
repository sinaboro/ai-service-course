# 문제 2. data/members.csv 의 spend("12,000원" 모양 글자)를 숫자로 바꾸세요. 숫자로 못 바꾸는 "없음" 은 빈 값으로 두고, 빈 값 개수와 평균 구매액(정수)을 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "members.csv")

text = df["spend"].str.replace(",", "").str.replace("원", "")   # 쉼표 · "원" 지우기
df["spend"] = pd.to_numeric(text, errors="coerce")             # "없음" → NaN
print("빈 값:", df["spend"].isna().sum())
print("평균 구매액:", round(df["spend"].mean()))               # mean() 은 빈 값을 빼고 계산해요

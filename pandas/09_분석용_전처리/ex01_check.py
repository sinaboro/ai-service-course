# ex01_check.py : 전처리 1단계 — 데이터 살펴보기 (크기 · 자료형 · 빈 값 · 중복 · 요약 통계)
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "members.csv")

print(df.shape)                   # (행, 열)
print(df.head(3))
print(df.dtypes)                  # spend 가 숫자가 아니라 글자(str)예요 → 계산 불가
print("열별 빈 값:")
print(df.isna().sum())
print("중복 행 수:", df.duplicated().sum())   # 앞에 똑같은 행이 있으면 True
print(df.describe().round(1))     # 숫자 열만 요약: 개수 · 평균 · 최소 · 사분위 · 최대

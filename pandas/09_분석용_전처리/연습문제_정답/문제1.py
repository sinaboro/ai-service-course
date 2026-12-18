# 문제 1. data/members.csv 를 읽어 중복 행 수와 열별 빈 값 개수를 출력하고, 중복 행을 지운 뒤의 shape 를 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "members.csv")

print("중복 행 수:", df.duplicated().sum())   # 앞에 똑같은 행이 있으면 True → 개수
print(df.isna().sum())                       # 열별 빈 값 개수
df = df.drop_duplicates()                    # 새 표를 돌려주니 다시 df 에 담아요
print("중복 제거 후:", df.shape)

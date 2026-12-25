# 문제 1. data/members.csv 를 읽어 중복 행 수와 열별 빈 값 개수를 출력하고, 중복 행을 지운 뒤의 shape 를 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "members.csv")

# TODO 1: ① df.duplicated().sum() 으로 중복 행 수를 세어 출력해요 (앞에 똑같은 행이 있으면 True)
#         ② df.isna().sum() 으로 열별 빈 값 개수를 출력해요
#         ③ df.drop_duplicates() 로 중복을 지워 다시 df 에 담고 shape 를 출력해요

# ▶ 이렇게 나오면 성공
#   중복 행 수: 3
#   member_id       0
#   age             3
#   gender          0
#   region          0
#   channel         0
#   visits          0
#   spend           0
#   satisfaction    0
#   dtype: int64
#   중복 제거 후: (60, 8)

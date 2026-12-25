# 문제 5. [도전] data/members_clean.csv 로 머신러닝 학습용 표를 만드세요: member_id 는 빼고, spend 는 IQR 위쪽 경계로 clip, gender · region · channel 은 원-핫 인코딩, visits 와 spend 는 최소-최대 스케일링. 완성된 표의 shape, 열 목록, 빈 값 총개수, 앞 3줄을 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "members_clean.csv")

# TODO 1: df.drop(columns=["member_id"]) 로 회원 번호 열을 빼고 다시 df 에 담아요 (번호는 학습에 도움이 안 돼요)

# TODO 2: ① spend 의 q1, q3 를 .quantile() 로 구해 위쪽 경계 q3 + 1.5 × (q3 - q1) 을 계산해요
#         ② spend 열에 .clip(upper=경계) 를 써서 경계보다 큰 값을 경계 값으로 낮춰요

# TODO 3: pd.get_dummies(df, columns=[글자 열 3개], dtype=int) 로 gender · region · channel 을 0/1 열로 바꿔 다시 df 에 담아요

# TODO 4: ① for 로 visits 와 spend 열을 하나씩 처리해요
#         ② (값 - 최솟값) ÷ (최댓값 - 최솟값) 으로 0 ~ 1 사이로 바꿔 다시 넣어요

# TODO 5: ① df.shape 와 열 목록 df.columns.tolist() 를 출력해요
#         ② df.isna().sum().sum() 으로 빈 값 전체 개수를 출력해요
#         ③ df.head(3).round(2).T 로 앞 3줄을 세로로 돌려 출력해요 (열이 많을 때 보기 편해요)

# ▶ 이렇게 나오면 성공
#   (60, 12)
#   ['age', 'visits', 'spend', 'satisfaction', 'gender_F', 'gender_M', 'region_경기', 'region_부산', 'region_서울', 'channel_app', 'channel_store', 'channel_web']
#   빈 값: 0
#                      0      1      2
#   age            58.00  26.00  19.00
#   visits          0.24   0.05   0.24
#   spend           0.91   0.16   0.84
#   satisfaction    5.00   3.00   4.00
#   gender_F        1.00   0.00   1.00
#   gender_M        0.00   1.00   0.00
#   region_경기       1.00   1.00   0.00
#   region_부산       0.00   0.00   1.00
#   region_서울       0.00   0.00   0.00
#   channel_app     0.00   0.00   1.00
#   channel_store   0.00   1.00   0.00
#   channel_web     1.00   0.00   0.00

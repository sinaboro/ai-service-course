# 문제 5. [도전] data/members_clean.csv 로 머신러닝 학습용 표를 만드세요: member_id 는 빼고, spend 는 IQR 위쪽 경계로 clip, gender · region · channel 은 원-핫 인코딩, visits 와 spend 는 최소-최대 스케일링. 완성된 표의 shape, 열 목록, 빈 값 총개수, 앞 3줄을 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "members_clean.csv")

# TODO 1: 회원 번호는 학습에 쓸모없는 열

# TODO 2: 1) 이상치 잘라내기: spend 의 IQR 위쪽 경계보다 큰 값은 경계 값으로

# TODO 3: 2) 원-핫 인코딩: 글자 열 → 0/1 열 여러 개

# TODO 4: 3) 최소-최대 스케일링: 0 ~ 1 로 (이상치를 먼저 처리해서 값이 고르게 퍼져요)

# TODO 5: 열별 합계를 한 번 더 더해 전체 개수
#         열이 많아서 행 ↔ 열을 바꿔 세로로 보기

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
